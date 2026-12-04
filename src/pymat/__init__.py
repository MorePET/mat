"""
pymat - Hierarchical material library for CAD applications.

Features:
- Chainable hierarchy: stainless.s316L.electropolished.apply_to(part)
- Direct access: s316L.apply_to(part) (auto-registered if no collision)
- Property inheritance: children inherit parent properties
- Lazy loading: categories load on first access
- periodictable integration: auto-fill density from formula
- Visual PBR via Material.vis: roughness, metallic, textures, finishes
- Unit-aware properties with Pint for dimensional analysis

Usage:
    from pymat import stainless, aluminum, lyso, s304, T6, ureg

    # Chainable
    housing = stainless.s316L.electropolished.apply_to(Box(50, 50, 10))

    # Direct access
    crystal = lyso.apply_to(Box(10, 10, 30))
    bracket = s304.apply_to(Box(30, 20, 5))

    # Check properties
    print(housing.material.vis.roughness)
    print(crystal.material.properties.optical.light_yield)

    # Unit-aware calculations
    density_qty = stainless.s304.properties.mechanical.density_qty
    density_kg_m3 = density_qty.to('kg/m^3')

    # Temperature-dependent properties
    k_at_100c = stainless.properties.thermal.thermal_conductivity_at(100 * ureg.degC)
"""

from __future__ import annotations

from typing import TYPE_CHECKING, Dict

if TYPE_CHECKING:
    from .core import Material

# Exports
from . import factories, registry, vis

# `pymat.materials` — typed registry surface (Mapping + callable + filterable).
# Imported here AFTER `_lookup` is in scope (defined further down in this file)
# AND after `registry` is imported, because the class delegates to both at
# call-time. See the trifecta usage in tests/test_materials_registry.py.
from ._build123d import pymat_of
from ._registry import _Materials as _MaterialsClass  # noqa: E402
from .core import Material
from .enrichers import enrich_all, enrich_from_matproj, enrich_from_periodictable
from .loader import load_category, load_toml
from .properties import (
    AllProperties,
    ComplianceProperties,
    ElectricalProperties,
    ManufacturingProperties,
    MechanicalProperties,
    OpticalProperties,
    SourcingProperties,
    ThermalProperties,
)
from .search import search
from .sources import Absent, Source
from .surfaces import Surface, surfaces
from .units import ureg
from .vis import FinishEntry, Vis, VisDeltas

# Rewrite __module__ so consumers (and Sphinx, IDE autoimport, pyright)
# see the canonical public path. Same convention as Vis/Source/etc.
_MaterialsClass.__module__ = "pymat"
materials = _MaterialsClass()

__version__ = "3.11.0"  # x-release-please-version
__all__ = [
    "Material",
    "AllProperties",
    "MechanicalProperties",
    "ThermalProperties",
    "ElectricalProperties",
    "OpticalProperties",
    "ManufacturingProperties",
    "ComplianceProperties",
    "SourcingProperties",
    "Source",
    "Absent",
    "Surface",
    "surfaces",
    "ureg",
    "load_toml",
    "load_category",
    "search",
    "materials",
    "enrich_from_periodictable",
    "enrich_from_matproj",
    "enrich_all",
    "factories",
    "vis",
    # Vis domain types — also re-exported on top-level pymat so consumers
    # can `from pymat import Vis` without a second import line.
    # The canonical home stays pymat.vis (per the public-API contract in
    # pymat/vis/__init__.py); this is just a convenience alias.
    "Vis",
    "VisDeltas",
    "FinishEntry",
    # build123d >= 0.12 bridge helper (see ._build123d). Exported so
    # consumers can recover the pymat Material from a build123d Shape
    # whose ``.material`` is a wrapped ``FinishedMaterial``.
    "pymat_of",
]

# ============================================================================
# Lazy Loading State
# ============================================================================

_LOADED_CATEGORIES: set[str] = set()


# Category to base materials mapping
_CATEGORY_BASES: Dict[str, list[str]] = {
    "metals": [
        "stainless",
        "aluminum",
        "copper",
        "tungsten",
        "lead",
        "titanium",
        "brass",
        "inconel625",
        "inconel718",
        "kovar",
        "mu_metal",
        "OFHC",
        "beryllium",
        "tantalum",
        "gadolinium",
        "lutetium",
    ],
    "scintillators": [
        "lyso",
        "bgo",
        "nai",
        "csi",
        "labr3",
        "pwo",
        "plastic_scint",
        "gagg",
        "lso",
        "cebr3",
        "sri2",
    ],
    "plastics": [
        "peek",
        "delrin",
        "ultem",
        "ptfe",
        "esr",
        "nylon",
        "pla",
        "abs",
        "petg",
        "tpu",
        "vespel",
        "torlon",
        "pctfe",
        "pmma",
        "pe",
        "pc",
        "g10",
        "cfrp_t700",
        "pvdf",
        "pfa",
        "fep",
        "pu_foam",
        "epotek301",
        "bc630",
        "borated_pe",
    ],
    "ceramics": [
        "alumina",
        "zirconia",
        "sic",
        "macor",
        "shapal",
        "glass",
        "beryllia",
        "yttria",
        "aln",
        "ltcc951",
        "sapphire",
        "si3n4",
        "baso4",
        "concrete_ordinary",
    ],
    "electronics": ["fr4", "rogers", "kapton", "copper_pcb", "solder"],
    "liquids": ["water", "heavy_water", "mineral_oil", "glycerol", "silicone_oil"],
    "gases": [
        "air",
        "nitrogen",
        "oxygen",
        "argon",
        "co2",
        "helium",
        "hydrogen",
        "neon",
        "xenon",
        "methane",
        "vacuum",
        "sf6",
    ],
}


def _ensure_loaded(category: str) -> None:
    """Load a material category if not already loaded."""
    if category not in _LOADED_CATEGORIES:
        try:
            load_category(category)
            _LOADED_CATEGORIES.add(category)
        except FileNotFoundError:
            raise FileNotFoundError(
                f"Material category '{category}' not found. "
                f"Available categories: {list(_CATEGORY_BASES.keys())}"
            )


def _ensure_material_loaded(name: str) -> None:
    """Ensure a specific material is loaded by finding its category."""
    # Check if already in registry
    if registry.get(name):
        return

    # Try each category
    for category, bases in _CATEGORY_BASES.items():
        if name in bases or name.lower() in [b.lower() for b in bases]:
            _ensure_loaded(category)
            if registry.get(name):
                return

    # If still not found, raise error with helpful message
    all_bases = []
    for bases in _CATEGORY_BASES.values():
        all_bases.extend(bases)
    raise AttributeError(f"Material '{name}' not found. Available materials: {all_bases}")


def __getattr__(name: str) -> Material:
    """
    Lazy-load materials on first access.

    Usage:
        from pymat import stainless  # triggers lazy load of metals.toml
        from pymat import lyso       # triggers lazy load of scintillators.toml
    """
    if name.startswith("_"):
        raise AttributeError(f"module 'pymat' has no attribute '{name}'")

    # Try to find and load the material
    _ensure_material_loaded(name)

    # Retrieve from registry
    material = registry.get(name)
    if material:
        return material

    raise AttributeError(f"module 'pymat' has no attribute '{name}'")


def _lookup(name_or_key: str) -> Material:
    """Exact-lookup implementation for ``pymat["..."]``.

    Resolves ``name_or_key`` against the registered material library via
    ``search(..., exact=True)``. Raises ``KeyError`` for empty queries,
    misses, and ambiguous matches — the candidate list is attached to
    the error message so the user can pick.

    Backing the subscript form (``pymat["Stainless Steel 304"]``) is the
    idiomatic Python-registry pattern (see ``os.environ``, ``sys.modules``,
    ``collections.ChainMap``) — raises on miss by convention, unlike
    ``dict.get`` which returns None.
    """
    if not isinstance(name_or_key, str):
        raise TypeError(f"pymat[...] takes a string key or name, got {type(name_or_key).__name__}")
    if not name_or_key.strip():
        raise KeyError("pymat[...] requires a non-empty material name or key; got empty/whitespace")

    hits = search(name_or_key, exact=True, limit=50)
    if not hits:
        # Offer the closest fuzzy matches so the user can see what was
        # close — far more useful than a bare KeyError.
        fuzzy = search(name_or_key, limit=5)
        if fuzzy:
            suggestions = ", ".join(repr(m.name) for m in fuzzy)
            raise KeyError(
                f"No material matches {name_or_key!r} exactly. "
                f"Close matches: {suggestions}. "
                f"Use pymat.search({name_or_key!r}) for the full fuzzy list."
            )
        raise KeyError(f"No material matches {name_or_key!r}")
    if len(hits) > 1:
        names = ", ".join(repr(m.name) for m in hits[:8])
        raise KeyError(
            f"Ambiguous: {len(hits)} materials match {name_or_key!r} "
            f"(key, name, or grade). Candidates: {names}"
            f"{' …' if len(hits) > 8 else ''}. "
            f"Use a more specific query or index by key."
        )
    return hits[0]


# Install module-level __getitem__ so ``pymat["Stainless Steel 304"]`` works.
# PEP 562 covers module-level __getattr__ but not __getitem__; the standard
# pattern is to swap the module's __class__ for a subtype of ModuleType that
# defines __getitem__. Python's import machinery is unaffected.
import sys as _sys  # noqa: E402 — must run after _lookup / Material definitions
import types as _types  # noqa: E402 — same reason


class _PymatModule(_types.ModuleType):
    def __getitem__(self, key: str) -> Material:  # type: ignore[override]
        return _lookup(key)

    def __contains__(self, key: str) -> bool:  # type: ignore[override]
        try:
            _lookup(key)
        except KeyError:
            return False
        return True


_sys.modules[__name__].__class__ = _PymatModule


def __dir__() -> list[str]:
    """Help IDE / REPL tab-completion discover available names.

    Returns the public ``__all__`` plus every lazy-loadable base material.
    Deriving from ``__all__`` (instead of a hardcoded subset) keeps tab
    completion in sync with the public surface — adding a new public
    name to ``__all__`` automatically surfaces it in ``dir(pymat)``.
    """
    known_materials: list[str] = []
    for bases in _CATEGORY_BASES.values():
        known_materials.extend(bases)
    return list(__all__) + known_materials


def load_all() -> Dict[str, Material]:
    """
    Load all material categories.

    Useful if you want everything available at startup.

    Returns:
        Dictionary of {name -> Material} for all registered materials
    """
    for category in _CATEGORY_BASES.keys():
        _ensure_loaded(category)

    return registry.list_all()
