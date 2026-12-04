"""
Tests for the build123d >= 0.12 FinishedMaterial bridge
(see pymat/_build123d.py).

gumyr/build123d#1270 made ``Shape.material`` strict: the setter only
accepts a ``bd_materials.FinishedMaterial``, a ``str`` naming a catalog
entry, or ``None``. ``Material.apply_to()`` wraps the pymat Material in
a ``FinishedMaterial`` for the strict path; this file pins that
behaviour -- the correct unit conversion from pymat's g/cm^3 density
to the kg/m^3 ``shape.mass()`` expects, the pymat back-reference that
``pymat_of()`` reads, and graceful degradation when a material has no
density.

Skipped when bd_materials isn't importable (build123d < 0.12 install),
where ``apply_to`` keeps the pre-#1270 behaviour exercised by the other
test modules.
"""

from __future__ import annotations

import pytest

from pymat import Material, pymat_of

# All tests in this module require bd_materials -- that's the strict-setter
# path. Skip cleanly on legacy installs.
bd_materials = pytest.importorskip("bd_materials")
pytest.importorskip("build123d")


def _mass_g(shape) -> float:
    """build123d >= 0.12 exposes ``.mass()`` as a method on Shape that
    returns grams; older releases wrote the computed mass to a plain
    attribute. Normalise."""
    return shape.mass() if callable(shape.mass) else shape.mass


class TestFinishedMaterialWrap:
    def test_apply_to_wraps_in_finished_material(self):
        """``apply_to`` on a build123d Shape produces a FinishedMaterial
        under the strict setter, with the pymat back-reference set."""
        from build123d import Box

        from pymat import stainless

        shape = Box(10, 10, 10)
        stainless.s304.apply_to(shape)

        fm = shape.material
        assert isinstance(fm, bd_materials.FinishedMaterial)
        # ``.material`` is the range-table material; ``.pymat`` is the
        # back-reference the bridge writes.
        assert fm.material.pymat is stainless.s304
        # ``pymat_of`` reads the same back-reference publicly.
        assert pymat_of(shape) is stainless.s304
        # ``FinishedMaterial.name`` delegates to the range material name,
        # which is the pymat Material's chainable name.
        assert fm.name == "Stainless Steel 304"

    def test_to_finished_material_public_method(self):
        """``Material.to_finished_material()`` returns a FinishedMaterial
        without needing a Shape -- useful for direct consumers."""
        from pymat import stainless

        fm = stainless.s304.to_finished_material()
        assert isinstance(fm, bd_materials.FinishedMaterial)
        assert fm.material.pymat is stainless.s304
        assert fm.material.density == pytest.approx(8_000.0)  # kg/m^3


class TestMassConversion:
    """``shape.mass()`` reads density off ``FinishedMaterial.material``
    and returns grams. pymat stores density in g/cm^3; the bridge
    converts by multiplying by 1000 to get kg/m^3. A unit-conversion
    bug would surface as a 1000x or 1e-6x mass error."""

    @pytest.mark.parametrize(
        ("material_name", "density_g_cm3"),
        [
            ("pmma", 1.18),  # acrylic, a standard mid-density plastic
            ("pe", 0.95),  # polyethylene, a standard low-density plastic
        ],
    )
    def test_plastic_cube_mass(self, material_name, density_g_cm3):
        """A 10 mm plastic cube (1 cm^3) should weigh density g."""
        from build123d import Box

        mat = Material(name=material_name.upper())
        mat.properties.mechanical.density = density_g_cm3  # g/cm^3

        shape = Box(10, 10, 10)
        mat.apply_to(shape)

        # 1 cm^3 of material at ``density_g_cm3`` weighs exactly that
        # many grams, independent of shape geometry.
        assert _mass_g(shape) == pytest.approx(density_g_cm3, rel=1e-6)

    def test_metal_cube_mass_stainless(self):
        """Stainless steel 304 at 8.0 g/cm^3: a 20 mm cube (8 cm^3)
        should weigh 64 g."""
        from build123d import Box

        from pymat import stainless

        shape = Box(20, 20, 20)
        stainless.s304.apply_to(shape)

        assert _mass_g(shape) == pytest.approx(64.0, rel=1e-6)

    def test_density_unit_conversion_is_kg_per_m3(self):
        """The RangeMaterial on the FinishedMaterial carries density in
        kg/m^3, which is exactly 1000 x the pymat g/cm^3 value."""
        from pymat import stainless

        pymat_density_g_cm3 = stainless.s304.properties.mechanical.density
        fm = stainless.s304.to_finished_material()
        assert fm.material.density == pytest.approx(1000.0 * pymat_density_g_cm3)


class TestRoundTrip:
    def test_pymat_of_recovers_chained_material(self):
        """A chained material (stainless.s316L.electropolished) survives
        the FinishedMaterial wrap: ``pymat_of(shape)`` returns the same
        instance with the full hierarchical path intact."""
        from build123d import Box

        from pymat import stainless

        shape = Box(5, 5, 5)
        chained = stainless.s316L.electropolished
        chained.apply_to(shape)

        assert pymat_of(shape) is chained
        assert pymat_of(shape).path == "stainless.s316L.electropolished"
        # Reach back through the shape for a property only the pymat
        # Material carries (not the range-table surface).
        assert pymat_of(shape).treatment == "electropolished"

    def test_pymat_of_on_finished_material_directly(self):
        """``pymat_of`` also accepts a FinishedMaterial directly."""
        from pymat import stainless

        fm = stainless.s304.to_finished_material()
        assert pymat_of(fm) is stainless.s304

    def test_pymat_of_on_legacy_pymat_material_passthrough(self):
        """``pymat_of`` is a round-trip on a pymat Material too, so the
        helper works uniformly regardless of which setter path
        ``apply_to`` took."""
        from pymat import stainless

        assert pymat_of(stainless.s304) is stainless.s304


class TestWithoutDensity:
    """``apply_to`` on a density-less Material must not raise."""

    def test_apply_to_without_density_does_not_raise(self):
        from build123d import Box

        shape = Box(10, 10, 10)
        mat = Material(name="Unknown")  # no density
        # Must not raise under the strict setter.
        mat.apply_to(shape)
        assert pymat_of(shape) is mat


class TestCustomObjectPath:
    """Non-build123d custom objects keep the legacy ``obj.material =
    pymat.Material`` behaviour; the strict setter only runs for build123d
    Shapes (detected via isinstance check against ``Shape``)."""

    def test_dict_like_object_still_gets_pymat_material(self):
        mat = Material(name="Plain")
        mat.properties.mechanical.density = 1.0

        class Part:
            pass

        obj = Part()
        mat.apply_to(obj)

        # Not wrapped.
        assert obj.material is mat
        # And pymat_of handles that shape too.
        assert pymat_of(obj) is mat
