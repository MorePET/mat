"""
build123d >= 0.12 compatibility layer.

build123d 0.12 (gumyr/build123d#1270) made ``Shape.material`` strict: the
setter only accepts a ``bd_materials.FinishedMaterial``, a ``str`` naming a
catalog entry, or ``None``. Assigning a bare pymat ``Material`` now raises
``TypeError`` -- which breaks ``Material.apply_to(shape)``, and every
downstream consumer that relied on it (e.g. MorePET/cad-phantoms#6).

This module bridges the two worlds:

- ``_PymatRangeMaterial`` -- a frozen ``bd_materials.core.RangeMaterial``
  subclass that carries the pymat ``Material`` back-reference alongside the
  density that build123d's ``Shape.mass()`` needs.
- ``to_finished_material(m)`` -- wraps a pymat ``Material`` as the
  ``FinishedMaterial`` the strict setter now requires, with the per-part
  colour / roughness / opacity sourced from ``m.vis``.
- ``pymat_of(obj)`` -- recovers the pymat ``Material`` from either a
  build123d ``Shape`` whose ``.material`` is a wrapped ``FinishedMaterial``
  or from the ``FinishedMaterial`` itself. Users still on build123d < 0.12
  keep the simple ``shape.material -> pymat.Material`` path, and this
  helper handles that case too.

Nothing here is imported eagerly from ``pymat``; the adapter is lazy so a
pymat install without build123d keeps zero extra dependencies.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import TYPE_CHECKING, Any, ClassVar, Optional

if TYPE_CHECKING:
    from .core import Material


# ---------------------------------------------------------------------------
# Feature detection: do we have the bd_materials package?
# ---------------------------------------------------------------------------
# bd_materials is a hard dependency of build123d >= 0.12 (pulled transitively
# by the build123d wheel), so its presence is a reliable signal that the
# strict ``Shape.material`` setter is in effect. Users on build123d < 0.12
# won't have it, and we fall back to the legacy ``shape.material = <pymat>``
# path for them.
try:
    from bd_materials import FinishedMaterial as _FinishedMaterial  # noqa: F401
    from bd_materials.core import RangeMaterial as _RangeMaterial

    HAS_BD_MATERIALS = True
except Exception:  # pragma: no cover -- exercised by the legacy-path tests
    HAS_BD_MATERIALS = False
    _RangeMaterial = object  # type: ignore[assignment,misc]


# ---------------------------------------------------------------------------
# Density unit conversion
# ---------------------------------------------------------------------------
# pymat stores density in g/cm^3 (see properties.MechanicalProperties). The
# bd_materials RangeMaterial expects density in kg/m^3 (see its
# PROPERTY_UNITS table). 1 g/cm^3 == 1000 kg/m^3 exactly.
_G_PER_CM3_TO_KG_PER_M3 = 1000.0


def _density_kg_m3(material: "Material") -> Optional[float]:
    """pymat's g/cm^3 density expressed in kg/m^3, or ``None`` when absent."""
    density = material.properties.mechanical.density
    if density is None:
        return None
    # ``density`` may be a plain float, a ``ufloat`` from uncertainties, or any
    # other number-like. Coerce to float for bd_materials which uses ``float``
    # throughout its property fields.
    return float(density) * _G_PER_CM3_TO_KG_PER_M3


# ---------------------------------------------------------------------------
# The RangeMaterial subclass that carries the pymat back-reference
# ---------------------------------------------------------------------------
if HAS_BD_MATERIALS:

    @dataclass(frozen=True, kw_only=True)
    class _PymatRangeMaterial(_RangeMaterial):  # type: ignore[misc,valid-type]
        """A range-table material that also carries its pymat origin.

        Instances are produced by :func:`to_finished_material`. The pymat
        ``Material`` lives on ``.pymat`` so consumers can recover the full
        chemistry / nuclear / provenance surface from a build123d shape via
        ``shape.material.material.pymat``.

        Only the minimum range-table fields are modelled here (``density``);
        the richer per-category fields on
        ``bd_materials.core.SolidMaterial`` demand ``Range`` objects for
        every property, and pymat currently stores those as point values
        with ``uncertainties.ufloat`` noise -- mapping that into bd_materials
        ``Range(min, max)`` is a separate refactor (follow-up #TBD).
        """

        # The RangeMaterial base already declares ``name``, ``density``,
        # ``family`` and ``transparent``. ``category`` must be one of the
        # allowed strings in ``bd_materials.core.ALLOWED_CATEGORIES`` -- we
        # use the lowest-commitment one so the pbr fallback stays neutral
        # for pymat materials that span ceramics / scintillators / composite
        # categories not representable in the bd_materials taxonomy.
        category: ClassVar[str] = "generic"

        # Back-reference to the pymat Material. ``Optional[Any]`` rather
        # than ``Material`` to avoid a dataclass-import cycle; the public
        # accessor ``pymat_of`` type-narrows for callers.
        pymat: Optional[Any] = None

else:  # pragma: no cover -- exercised by the legacy-path tests
    _PymatRangeMaterial = None  # type: ignore[assignment,misc]


# ---------------------------------------------------------------------------
# Public helpers
# ---------------------------------------------------------------------------
def to_finished_material(material: "Material") -> Any:
    """Return a ``bd_materials.FinishedMaterial`` wrapping ``material``.

    The returned object is what build123d >= 0.12 wants on
    ``shape.material``. ``shape.material.material.pymat`` points back at the
    original pymat ``Material`` so consumers can still reach its chemistry /
    nuclear / provenance data.

    Raises:
        RuntimeError: when ``bd_materials`` is not installed. Callers should
            feature-detect via :data:`HAS_BD_MATERIALS` or call this only
            from paths that already know the strict setter is in effect.
    """
    if not HAS_BD_MATERIALS:
        raise RuntimeError(
            "bd_materials is not installed; install build123d >= 0.12 "
            "(which pulls bd_materials) to use to_finished_material()"
        )

    from bd_materials import FinishedMaterial

    density = _density_kg_m3(material)

    # ``density`` is required by RangeMaterial. For pymat materials without a
    # density (uncommon; usually mass() wasn't going to work anyway), fall
    # back to 0.0 so the wrap still succeeds -- ``Shape.compute_mass()``
    # treats 0.0 as "unknown" with a warning rather than raising. That
    # matches pymat's current apply_to() behaviour, which silently skipped
    # the mass assignment when density was absent.
    rm = _PymatRangeMaterial(
        name=material.name,
        density=density if density is not None else 0.0,
        family=None,
        transparent=_is_transparent(material),
        pymat=material,
    )

    vis = getattr(material, "vis", None)

    # Map pymat vis -> per-part FinishedMaterial choices. The constructor
    # rejects opacity / roughness on non-transparent materials (they are
    # only meaningful through the transparent-glass pbr path), so gate
    # those on ``transparent`` the same way bd_materials itself does.
    color = _coerce_color(getattr(vis, "base_color", None)) if vis is not None else None
    kwargs: dict[str, Any] = {}
    if color is not None:
        kwargs["color"] = color
    if rm.transparent and vis is not None:
        roughness = getattr(vis, "roughness", None)
        transmission = getattr(vis, "transmission", None)
        if roughness is not None:
            kwargs["roughness"] = float(roughness)
        if transmission is not None:
            # pymat ``vis.transmission`` is "how see-through" (0 = opaque,
            # 1 = fully clear); FinishedMaterial's ``opacity`` is the
            # inverse (0 = fully clear, 1 = opaque).
            kwargs["opacity"] = max(0.0, min(1.0, 1.0 - float(transmission)))

    return FinishedMaterial(rm, **kwargs)


def pymat_of(obj: Any) -> Optional["Material"]:
    """Recover the pymat ``Material`` from a shape or FinishedMaterial.

    Accepts:

    - A build123d ``Shape`` whose ``.material`` is a wrapped
      ``FinishedMaterial`` (build123d >= 0.12 path).
    - A ``bd_materials.FinishedMaterial`` directly.
    - A pymat ``Material`` (legacy build123d < 0.12 path, where
      ``apply_to`` writes the pymat ``Material`` straight onto
      ``shape.material``).
    - Any object whose ``.material`` is a pymat ``Material``.

    Returns ``None`` when no pymat ``Material`` can be recovered.
    """
    # Lazy import to keep the module import graph flat.
    from .core import Material

    candidate = obj

    if HAS_BD_MATERIALS:
        from bd_materials import FinishedMaterial

        # Unwrap a FinishedMaterial first: its own ``.material`` is a
        # RangeMaterial (not a pymat Material), so blindly dereferencing
        # ``.material`` on it would lose the back-reference.
        if isinstance(candidate, FinishedMaterial):
            return getattr(candidate.material, "pymat", None)

    # Dereference ``.material`` once for shapes / parts carrying one.
    if not isinstance(candidate, Material) and hasattr(candidate, "material"):
        candidate = candidate.material

    if isinstance(candidate, Material):
        return candidate

    if HAS_BD_MATERIALS:
        from bd_materials import FinishedMaterial

        if isinstance(candidate, FinishedMaterial):
            return getattr(candidate.material, "pymat", None)

    return None


# ---------------------------------------------------------------------------
# Small helpers kept at module scope so tests can import them if useful
# ---------------------------------------------------------------------------
def _is_transparent(material: "Material") -> bool:
    """A pymat material is transparent to build123d when its vis declares
    non-zero transmission or ior > 0. Mirrors how ``vis.transmission``
    drives alpha in the legacy ``apply_to`` path."""
    vis = getattr(material, "vis", None)
    if vis is None:
        return False
    transmission = getattr(vis, "transmission", None)
    if transmission is not None and float(transmission) > 0.0:
        return True
    return False


def _coerce_color(base_color: Any) -> Any:
    """Convert pymat's RGBA tuple to a build123d-friendly value.

    build123d's ``Color`` accepts ``(r, g, b)`` or ``(r, g, b, a)`` tuples
    with 0..1 floats directly, so for our purposes passing the tuple
    through unchanged is enough -- the ``FinishedMaterial`` constructor
    then wraps it via ``Color(color)``.
    """
    if base_color is None:
        return None
    # pymat stores RGBA; build123d accepts both RGB and RGBA. Keep as-is.
    return tuple(base_color)
