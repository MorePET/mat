# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [3.11.0](https://github.com/MorePET/mat/compare/v3.10.0...v3.11.0) (2026-12-04)


### Added

* **api:** pymat.materials registry (Mapping + callable + filterable) + tags schema ([#228](https://github.com/MorePET/mat/issues/228)) ([6c030bd](https://github.com/MorePET/mat/commit/6c030bd9aed04414cddd30de9b6846fcec9fc46f))
* **audit:** attach _sources to every TOML; delete license ratchet ([#175](https://github.com/MorePET/mat/issues/175)) ([#196](https://github.com/MorePET/mat/issues/196)) ([7ef7c73](https://github.com/MorePET/mat/commit/7ef7c7322f889c2c9dd9e5a8273f4c51c2f66cfa))
* **core:** support build123d 0.12/0.13 FinishedMaterial ([#246](https://github.com/MorePET/mat/issues/246)) ([a059e79](https://github.com/MorePET/mat/commit/a059e794d450aaabd0a99bd842ced7fcfb7af740))
* **data:** add 4 technical ceramics (AlN, LTCC 951, sapphire, Si3N4) ([#134](https://github.com/MorePET/mat/issues/134), [#135](https://github.com/MorePET/mat/issues/135), [#136](https://github.com/MorePET/mat/issues/136), [#137](https://github.com/MorePET/mat/issues/137)) ([#208](https://github.com/MorePET/mat/issues/208)) ([133a020](https://github.com/MorePET/mat/commit/133a0208ff9d40df693c9bc3b3dfabf1bf7dc693))
* **data:** add 4 vendor optical materials (EJ-200/BC-408, PU foam, EPO-TEK 301, BC-630) ([#118](https://github.com/MorePET/mat/issues/118), [#142](https://github.com/MorePET/mat/issues/142), [#143](https://github.com/MorePET/mat/issues/143), [#147](https://github.com/MorePET/mat/issues/147)) ([#213](https://github.com/MorePET/mat/issues/213)) ([61162fd](https://github.com/MorePET/mat/commit/61162fd77cc4f7de2aeba57549ff26139ecf2eb9))
* **data:** add 5 modern scintillators (GAGG, LSO:Ce, LaBr3:Ce, CeBr3, SrI2:Eu) ([#206](https://github.com/MorePET/mat/issues/206)) ([4d92f49](https://github.com/MorePET/mat/commit/4d92f499413beed758c3f5852d9104bc7ef9ca3b)), closes [#115](https://github.com/MorePET/mat/issues/115) [#116](https://github.com/MorePET/mat/issues/116) [#122](https://github.com/MorePET/mat/issues/122) [#123](https://github.com/MorePET/mat/issues/123) [#124](https://github.com/MorePET/mat/issues/124)
* **data:** add 5 specialty metals — Kovar, Mu-metal, OFHC Cu, Be, Ta ([#209](https://github.com/MorePET/mat/issues/209)) ([9334775](https://github.com/MorePET/mat/commit/9334775a451b96b035f89bcf9532fdfd4b9e643a))
* **data:** add borated PE, ordinary concrete, SF6 ([#144](https://github.com/MorePET/mat/issues/144), [#145](https://github.com/MorePET/mat/issues/145), [#146](https://github.com/MorePET/mat/issues/146)) ([#214](https://github.com/MorePET/mat/issues/214)) ([9cd5032](https://github.com/MorePET/mat/commit/9cd5032d948e102b030979ba66c1d83a06e7a943))
* **data:** add CFRP T700/epoxy and G10 composite laminates ([#210](https://github.com/MorePET/mat/issues/210)) ([8aa2a4a](https://github.com/MorePET/mat/commit/8aa2a4ac98fc816436377f1864b76ce2bd9427d2))
* **data:** add Gd and Lu rare-earth metals ([#132](https://github.com/MorePET/mat/issues/132), [#133](https://github.com/MorePET/mat/issues/133)) ([#211](https://github.com/MorePET/mat/issues/211)) ([1e9a0d3](https://github.com/MorePET/mat/commit/1e9a0d33db34965b6ed71de44bba793c3d31ba9f))
* **data:** add Inconel 625 and 718 nickel-base superalloys ([#207](https://github.com/MorePET/mat/issues/207)) ([8b8c226](https://github.com/MorePET/mat/commit/8b8c226cba476b6b928c35b1e5d9a1aa4cb9abb3))
* **data:** add PVDF, PFA, FEP fluoropolymers ([#140](https://github.com/MorePET/mat/issues/140), [#141](https://github.com/MorePET/mat/issues/141)) ([#212](https://github.com/MorePET/mat/issues/212)) ([1a6faad](https://github.com/MorePET/mat/commit/1a6faade292f06da539be13db12c8edc511d89b5))
* **optical:** wavelength curves, measured surface finishes, declared absences, rs-materials 0.3.0 ([#244](https://github.com/MorePET/mat/issues/244)) ([86329ff](https://github.com/MorePET/mat/commit/86329ffe21be807f3672648d49eab0e5b18c4ff7)), closes [#243](https://github.com/MorePET/mat/issues/243)
* **quality:** PEP 8 trailing-underscore hook + chainable rename ([#130](https://github.com/MorePET/mat/issues/130), [#218](https://github.com/MorePET/mat/issues/218)) ([#229](https://github.com/MorePET/mat/issues/229)) ([3c917b5](https://github.com/MorePET/mat/commit/3c917b59911e841dc991279e1b9e773591e6735b))
* **schema:** electrical sub-table additions ([#154](https://github.com/MorePET/mat/issues/154)) ([#191](https://github.com/MorePET/mat/issues/191)) ([4e7935f](https://github.com/MorePET/mat/commit/4e7935f68ff4b7e5623007a63e45b5cfafeb450d))
* **schema:** mechanical sub-table additions ([#151](https://github.com/MorePET/mat/issues/151)) ([#189](https://github.com/MorePET/mat/issues/189)) ([fd21d46](https://github.com/MorePET/mat/commit/fd21d46987e395c819d7288bf6c6d9da69450881))
* **schema:** new [magnetic] sub-table ([#155](https://github.com/MorePET/mat/issues/155)) ([#192](https://github.com/MorePET/mat/issues/192)) ([14fa448](https://github.com/MorePET/mat/commit/14fa4488a0cec5ab10fa782fdf6082379ac4c7ed))
* **schema:** new [nuclear] sub-table + py-mat[nuclear] extra ([#157](https://github.com/MorePET/mat/issues/157)) ([#195](https://github.com/MorePET/mat/issues/195)) ([e37d404](https://github.com/MorePET/mat/commit/e37d4048f1b606dfe4c174587834e20641b96a25))
* **schema:** new [vacuum] sub-table ([#156](https://github.com/MorePET/mat/issues/156)) ([#193](https://github.com/MorePET/mat/issues/193)) ([6b63c99](https://github.com/MorePET/mat/commit/6b63c998a37168a6ec309e485b1d75d1e1399ccb))
* **schema:** optical sub-table additions — scintillator/Geant4 ([#153](https://github.com/MorePET/mat/issues/153)) ([#194](https://github.com/MorePET/mat/issues/194)) ([113da96](https://github.com/MorePET/mat/commit/113da968a390583ea00ab55c946afa9195949639))
* **schema:** thermal sub-table additions ([#152](https://github.com/MorePET/mat/issues/152)) ([#190](https://github.com/MorePET/mat/issues/190)) ([0738dd2](https://github.com/MorePET/mat/commit/0738dd29e26fe4cf05b3d630362442fdff175ee0))
* **scripts:** extend Wikidata enricher to compounds + new properties ([#158](https://github.com/MorePET/mat/issues/158)) ([#198](https://github.com/MorePET/mat/issues/198)) ([e5692e3](https://github.com/MorePET/mat/commit/e5692e348928bb28384805e467f0fbcedbacb00a))
* **scripts:** mirror Geant4 G4NistManager constants for scintillators ([#167](https://github.com/MorePET/mat/issues/167)) ([#200](https://github.com/MorePET/mat/issues/200)) ([4895376](https://github.com/MorePET/mat/commit/48953765861bc9661f45ae3052db862328bc9f13))
* **scripts:** NIST WebBook (SRD 69) enricher for gases & liquids ([#159](https://github.com/MorePET/mat/issues/159)) ([#203](https://github.com/MorePET/mat/issues/203)) ([2386ab2](https://github.com/MorePET/mat/commit/2386ab22708bb729796bfea7c8dc34839045e609))
* **scripts:** PubChem enricher for small-molecule scalars ([#165](https://github.com/MorePET/mat/issues/165)) ([#204](https://github.com/MorePET/mat/issues/204)) ([c964f9a](https://github.com/MorePET/mat/commit/c964f9a4255b70cfcff9bbe5ea7e711133140503))
* **scripts:** refractiveindex.info enricher for n,k dispersion ([#164](https://github.com/MorePET/mat/issues/164)) ([#201](https://github.com/MorePET/mat/issues/201)) ([ee97441](https://github.com/MorePET/mat/commit/ee974410c21cd3b7d92e97a74b26a210945d5308))
* **scripts:** shared curation helpers (Phase 4 prep) ([#197](https://github.com/MorePET/mat/issues/197)) ([e4e507b](https://github.com/MorePET/mat/commit/e4e507b8b48d6ff93833529665d0e1e07b2e495e))


### Fixed

* **api:** close trailing public-surface gaps + add 3 contract test suites ([#215](https://github.com/MorePET/mat/issues/215)) ([9feb14f](https://github.com/MorePET/mat/commit/9feb14f689ef44c8d03820a41f101129e0c0afb5))
* **vis:** custom __repr__ overlays lazy state on field section (closes mat[#221](https://github.com/MorePET/mat/issues/221)) ([#232](https://github.com/MorePET/mat/issues/232)) ([bc6536d](https://github.com/MorePET/mat/commit/bc6536dca8b088e62819c81c2ea32ac9518b92f5))
* **vis:** graceful scalar-only sources (closes [#222](https://github.com/MorePET/mat/issues/222)) ([#225](https://github.com/MorePET/mat/issues/225)) ([b8d670c](https://github.com/MorePET/mat/commit/b8d670cab8013125b27c11070749026a326d943b))


### Changed

* **vis:** catalog-aware render dispatch + Match-aware browse + Material shortcuts ([#231](https://github.com/MorePET/mat/issues/231)) ([d9320f0](https://github.com/MorePET/mat/commit/d9320f018d6a11f3b2c636fb393d49b4d13e9e23))


### Documentation

* **data:** MIL-HDBK-5J citations for aerospace alloys ([#166](https://github.com/MorePET/mat/issues/166)) ([#205](https://github.com/MorePET/mat/issues/205)) ([58719de](https://github.com/MorePET/mat/commit/58719de1dbb13d1b7d9044fd20a0229bd82de339))
* **data:** primary-paper citations for scintillator entries ([#170](https://github.com/MorePET/mat/issues/170)) ([#202](https://github.com/MorePET/mat/issues/202)) ([7f6e8c4](https://github.com/MorePET/mat/commit/7f6e8c4c7e7ad41f9488dc2e7e237f8409bfd891))
* **policy:** expand off-limits sources list ([#173](https://github.com/MorePET/mat/issues/173)) ([#199](https://github.com/MorePET/mat/issues/199)) ([7fb9cd9](https://github.com/MorePET/mat/commit/7fb9cd954b26f1898792f8b044ec839f45603afc))
* **readme:** add 3.11 feature examples to compiled README ([#216](https://github.com/MorePET/mat/issues/216)) ([82e141c](https://github.com/MorePET/mat/commit/82e141c8fcdcd02c94e6b3d52c301da1ebf56344))
* record that CARGO_REGISTRY_TOKEN is gone ([024ceed](https://github.com/MorePET/mat/commit/024ceed114f4f2798250709fca359ad6c4392157))

## [3.10.0] - 2026-05-06

Schema-foundation milestone rolls up four feature PRs (provenance,
stddev sugar, licensing gate, T-dependent curves) plus a public-API
clarification on `Vis`. Foundation for the broader schema-expansion
work tracked in #151–#157.

### Added

* **`_sources` provenance table** ([#150](https://github.com/MorePET/mat/issues/150) / [#182](https://github.com/MorePET/mat/pull/182)).
  TOML now supports `[<material>._sources]` with keyed-by-property-path
  citations and a `_default` fallback. Parent-overlay inheritance works
  the same way as other property tables. New `pymat.sources` module
  exports a frozen `Source` dataclass (`citation`, `kind`, `ref`,
  `license`, `note`), short-alias resolution (`density` →
  `mechanical.density`), and `parse_sources_table` /
  `merge_sources` helpers. This is the foundation for the licensing
  gate (below) and the schema-expansion milestone.

* **`_stddev` sibling sugar + ufloat boundary helper**
  ([#149](https://github.com/MorePET/mat/issues/149) / [#183](https://github.com/MorePET/mat/pull/183)).
  Per [ADR-0003](https://github.com/MorePET/mat/blob/main/docs/decisions/0003-schema-foundation.md),
  `_stddev` lands as loader sugar, not as parallel dataclass fields.
  The existing in-value `{nominal, stddev}` form is now routed
  through `_parse_value` for property scalars (it already worked for
  compositions). Both the canonical and sibling-sugar forms work;
  specifying both for the same property is a hard error.

* **Data-licensing policy + CI license gate**
  ([#174](https://github.com/MorePET/mat/issues/174) / [#184](https://github.com/MorePET/mat/pull/184)).
  Lands `docs/data-policy.md` (legal context, allowed licenses,
  off-limits sources, attribution contract) plus
  `scripts/check_licenses.py`, a stdlib-only CI gate that walks every
  `_sources` entry and blocks on missing / `unknown` / invalid
  license. Turns the `_sources.<key>.license` field added in #150
  from "parsed" into "required for merge."

* **T-dependent property curves**
  ([#148](https://github.com/MorePET/mat/issues/148) / [#185](https://github.com/MorePET/mat/pull/185)).
  TOML now supports `<prop>_curve = {temps_K = [...], values = [...]}`
  with linear interpolation across nine properties:
  `thermal_conductivity`, `specific_heat`, `thermal_expansion`,
  `youngs_modulus`, `yield_strength`, `resistivity`,
  `refractive_index`, `light_yield`, `decay_time`. Out-of-range
  queries clamp to endpoints; mixed scalar + curve entries are
  rejected at load time.

### Fixed

* **`Vis` is officially a public class**
  ([#98](https://github.com/MorePET/mat/issues/98) /
  [mat-vis #282](https://github.com/MorePET/mat-vis/issues/282) /
  [#186](https://github.com/MorePET/mat/pull/186)).
  `Vis`, `VisDeltas`, and `FinishEntry` have been re-exported from
  `pymat.vis` since 3.4 / 3.6 / 3.8 respectively, but their
  `__module__` attribute still pointed at the private `pymat.vis._model`
  location — so `type(material.vis)`, `repr`, IDE auto-import
  suggestions, and Sphinx cross-references all surfaced the
  underscore-prefixed path, pushing downstream code (build123d,
  ocp_vscode) toward `from pymat.vis._model import Vis`. The
  re-export site now rewrites `__module__` to `"pymat.vis"`, and the
  `pymat.vis` docstring documents the public-API contract explicitly:
  field names and constructor signatures of `Vis` / `VisDeltas` /
  `FinishEntry` follow semver. The `Vis` field set mirrors glTF 2.0 /
  Three.js MeshPhysicalMaterial — a stable external spec, so the
  freeze cost is intentionally low. Underscore-prefixed names
  (`Vis._finish`, `Vis._textures`, `pymat.vis._model`,
  `pymat.vis._client`) remain private and may change without notice.

  Pinned by `tests/test_vis.py::TestPublicApiContract` so a future
  refactor that moves the implementation can't silently regress the
  public path.

## [3.9.0] - 2026-05-05

Two UX fixes surfaced via live MCP testing of the new
[`pymat-mcp`](https://pypi.org/project/pymat-mcp/) server (an agent
hit both failures within minutes of being given access). One data
fix, one search-engine rewrite.

### Fixed

* **`pymat["Aluminum 6061"]`** now resolves
  ([#178](https://github.com/MorePET/mat/issues/178)). The
  `[aluminum.a6061]` parent node was previously declared with
  `name = "Aluminum 6061-T6"` — the parent lied about itself as the
  already-tempered form, so subscript lookup of the bare alloy name
  raised `KeyError`. By contrast `Aluminum 7075` (sibling alloy) had
  always shipped correctly. Renamed the parent to `"Aluminum 6061"`;
  the `[aluminum.a6061.T6]` child keeps `"Aluminum 6061-T6"`. Now
  mirrors the long-shipped stainless pattern (`Stainless Steel 316L`
  parent, `Stainless Steel 316L - Electropolished` children). Audit
  swept all other categories — 6061 was the lone outlier.

* **Heavy-typo search now works** ([#179](https://github.com/MorePET/mat/issues/179)).
  `pymat.search("Stinless Stl 304")` previously returned `[]` —
  agents who mistyped lost their recovery path. The matcher was
  documented as "fuzzy" but actually did substring containment per
  token (`if token in target`). Replaced with rapidfuzz
  `partial_ratio >= 75` per token, weighted by similarity for
  ranking. Catches one- and two-character typos; conjunctive contract
  preserved (every token must clear threshold somewhere). Validated
  cases in `tests/test_search.py::TestTypoTolerance`.

### Changed

* **New runtime dep: `rapidfuzz>=3.0`** — pure-Rust wheel, broad
  platform support, no compile burden. Pulled in for #179. The
  scoring change is backwards-compatible for queries that previously
  matched: substring containment scores 100 under `partial_ratio`,
  so the new path strictly widens the hit set without dropping
  existing matches.

### Tests

* **+4 tests for #178** in `test_lookup.py::TestAlloyParentNaming`
  pinning the parent/temper hierarchy and equality-of-pattern with
  stainless.
* **+4 tests for #179** in `test_search.py::TestTypoTolerance` —
  one-char typo finds stainless 304, transposed-digit grade finds
  6061, conjunctive contract holds with one fuzzy + one unrelated
  token, single-char drop still resolves.
* Existing `test_human_word_matches_name` widened to acknowledge that
  fuzzy `aluminum` legitimately also surfaces `alumina` (related
  ceramic) — pin only that the aluminum tree appears, not that hits
  are exclusive.

### Internal

* Independent code review of the lookup + search surface (third agent
  review of the session) traced both failures to their root causes:
  data shape for #178, scorer algorithm for #179. Recommended Option
  A (TOML rename) over Option B (lookup fallback) and Option C
  (aliases), arguing that "the cause is data, the symptom is in
  lookup" — fixes the *type* of bug, not the instance.

## [3.8.0] - 2026-05-04

Static-typing layer for `Vis.override` + PEP 561 marker so type
checkers (mypy / pyright / Pylance) actually pick it up. Closes
[#108](https://github.com/MorePET/mat/issues/108).

### Added

* **`pymat.vis.VisDeltas`** — `TypedDict(total=False)` enumerating every
  valid kwarg accepted by `Vis.override`. Used via PEP 692 `Unpack` so
  IDE completion surfaces every key and typos like `roughnes=` are
  rejected at edit time, not runtime. Use it to type helper functions
  that build delta dicts:

  ```python
  from pymat.vis import VisDeltas

  def polished_steel_deltas() -> VisDeltas:
      return {"roughness": 0.05, "finish": "polished"}

  shiny = steel.with_vis(steel.vis.override(**polished_steel_deltas()))
  ```

* **`pymat.vis.Vis`** + **`pymat.vis.FinishEntry`** — re-exported from
  the previously-private `_model` module. `Material.with_vis(vis: Vis)`
  shipped in 3.7.0 already implicitly required `Vis` in type hints;
  this ratifies the surface.

* **`src/pymat/py.typed`** — PEP 561 marker. Without it, mypy strict
  mode silently treated the whole package as untyped, nullifying every
  annotation. Now mypy + pyright both honor the inline types.

### Changed

* **`Vis.override` signature**: `**deltas: Any` → `**deltas: Unpack
  [VisDeltas]` (forward-ref; `Unpack` imported from `typing_extensions`
  only inside `TYPE_CHECKING`, so 3.10/3.11 type-check too without a
  runtime dep change). Backwards-compatible at runtime — same code
  path, same kwargs, same `TypeError` on unknowns.

### Notes

* **`VisDeltas.source` / `material_id` typed as bare `str`** (not
  `str | None`), even though the underlying `Vis` field is
  `str | None`. Reason: `override` routes identity through
  `set_identity`, which interprets `None` as "leave unchanged" rather
  than "clear" — so a hypothetical `override(source=None)` would
  silently no-op. Typing the kwarg as `str` enforces the kwargs idiom
  ("omit to leave alone") and keeps the type-checker contract honest.
  Caught by independent typing review before tagging.

### Internal

* Three independent reviews (typing correctness / API surface impact /
  fresh-user DX) on the typed-kwarg surface. Two real fixes landed
  before tagging: the `None`-semantics lie above, plus the missing
  `py.typed` marker without which half the value evaporated.

## [3.7.0] - 2026-05-04

Closes the registry-singleton mutation hazard end-to-end. 3.6.0
shipped `Vis.override(...)` for the visual side; 3.7.0 fixes two bugs
in that method, adds `Material.copy()` / `Material.with_vis(vis)` for
the parent layer, and updates the docs/example to teach the safe
pattern as canonical. All issues identified by independent
implementation / DX / coverage reviews of 3.6.0.

### Added

* **`Material.copy() -> Material`** — return a registry-detached copy
  of a Material. Deep-copies `_vis`, `properties`, and all
  property-group kwarg dicts; resets the texture cache (deepcopy
  bypasses `Vis.__post_init__` so the cache is zeroed explicitly);
  preserves `parent` for inheritance fallback; clears `_children` and
  `_key`. Closes the parent-singleton hazard
  ([#109](https://github.com/MorePET/mat/issues/109)).

* **`Material.with_vis(vis: Vis) -> Material`** — return a detached
  copy with the supplied Vis attached. The supplied Vis is
  *deep-copied* so callers passing the registry's own `m.vis` don't
  re-alias the singleton — essential because `with_vis` exists
  precisely to avoid that aliasing. Pairs with `Vis.override` for the
  canonical safe-derive pattern:

  ```python
  steel = pymat["Stainless Steel 304"]
  shiny = steel.with_vis(steel.vis.override(roughness=0.05, finish="polished"))
  pymat.vis.to_threejs(shiny)
  ```

### Fixed

* **`Vis.override(tier=...)` no longer clears `_finish`**
  ([#103](https://github.com/MorePET/mat/issues/103)). Tier is
  orthogonal to which finish-map entry is selected — finishes pin
  `(source, material_id)`, not tier — so a tier-only change must
  preserve the finish label. The stale-finish guard now only fires
  when `source` or `material_id` actually change.

* **`Vis.override(finishes=...)` deep-copies the supplied dict**
  ([#104](https://github.com/MorePET/mat/issues/104)). Previous
  behavior stored the caller's dict by reference, so a subsequent
  caller mutation leaked into the override result. Matches the
  docstring promise and `merge_from_toml` semantics.

### Documentation

* `Vis` class docstring rewritten to lead with the rule ("don't mutate
  the Vis on a registry Material") rather than jargon, and to spell out
  which Materials are shared vs. user-constructed
  ([#106](https://github.com/MorePET/mat/issues/106)).
* `examples/build123d_integration.py` polished-finish cell rewritten
  from `s304.vis.finish = "polished"` (with manual restoration) to
  `s304_polished = s304.with_vis(s304.vis.override(finish="polished"))`.
  The "restore so downstream cells see consistent state" workaround is
  no longer needed.
* New README section "Customizing Appearance Safely" between "Direct
  Material Access" and "Physics vs Visualization" — teaches the
  override/with_vis pattern as the canonical path with the hazard rule.
* `Vis.override` docstring clarifies it is the runtime mirror of TOML
  grade override (NOT a flat field substitution like
  `dataclasses.replace`), addresses [#107](https://github.com/MorePET/mat/issues/107)
  feedback (rename declined; added disambiguating note instead).

### Tests

* 16 new tests in `test_vis_override.py` (43 total) covering: tier-only
  finish preservation (#103), caller-dict deep-copy (#104), adapter
  round-trip, scalar-`None` reset, error-message quality, registry-
  data-decoupled fixtures, idempotence — all from the
  [#105](https://github.com/MorePET/mat/issues/105) coverage gap list.
* 25 tests in new `test_material_copy.py`: independence, identity-
  metadata preservation, registry detachment, parent-chain
  preservation, hazard closure, `with_vis` deep-copy contract, vis
  cache zeroing on copy, parent-mutation footgun, custom-Material
  copy, parent-level children-emptying.

### Internal

* Three independent design reviews (correctness / semantics / DX) on
  the 3.6.0 surface drove this release. Two real bugs caught
  (#103, #104) plus one mirror bug each in `with_vis` (caller-vis
  aliasing) and `copy` (cache zeroing) — all fixed before tagging.

## [3.6.0] - 2026-05-04

Responds to Bernhard's [build123d#1270](https://github.com/gumyr/build123d/pull/1270)
design comment. Adds `Vis.override(...)` (immutable derive helper) and
pins the gpuopen name-based lookup that landed in mat-vis-client 0.6.3,
unblocking the workflow Bernhard's `VisProperties` wrapper was working
around.

### Added

* **`Vis.override(**deltas) -> Vis`** — return a new Vis with the given
  deltas applied; the original is unchanged. Use this when deriving a
  tweaked variant from a registry instance (`pymat["..."]` returns the
  shared singleton, so direct mutation corrupts every other consumer of
  the same material). The `finishes` dict is deep-copied (matches
  `merge_from_toml` semantics — closes the registry-mutation hazard).
  Identity deltas route through `set_identity` for atomic invalidation;
  `finish=` is special-cased and applied last against the deep-copied
  finishes map; identity changes without an explicit `finish=` clear
  the now-stale `_finish` label. Unknown kwargs raise `TypeError`
  (catches `roughnes=` typos that `dataclasses.replace` accepts
  silently). 27 tests pin the semantics in `test_vis_override.py`.

  ```python
  steel = pymat["Stainless Steel 304"]
  polished = steel.vis.override(roughness=0.3, finish="polished")
  # steel.vis is unchanged; polished is independent.
  ```

* **`tests/test_e2e_vis.py::TestGpuopenNameLookup`** (5 tests) — pins
  human-readable name lookup for gpuopen materials. mat-vis-client
  0.6.3's `_resolve_material_id` accepts either UUID or normalized
  `mat_vis.name` from the index for `fetch_all_textures` and `mtlx`
  ([mat-vis#143](https://github.com/MorePET/mat-vis/issues/143)), so
  `vis.material_id = "Portoro Green Marble"` flows through without
  py-mat needing a code change. Pinned because the typed errors
  (`UnknownMaterialError`, `MaterialNotStagedError`,
  `AmbiguousMaterialError`) are now part of the consumer-facing
  contract.

### Internal

* Three independent design reviews (DX / implementation / boundary)
  converged on `Vis.override` (ship it) and rejected `texture_scale`
  on Vis (per-instance UV transform, not a material property —
  belongs in the consumer's render-time layer). The `Material.create
  (..., **pbr_kwargs)` shorthand was also rejected for re-smearing
  visual concerns into the domain constructor; users should write
  `pymat["aluminum"].vis.override(roughness=0.6)` instead.

## [3.5.0] - 2026-05-03

Substrate compatibility release. mat-vis 0.6.0 moved data hosting from
sharded parquet/tar bundles to per-file Hugging Face commits
([ADR-0007 + ADR-0012](https://github.com/MorePET/mat-vis)) and the
reference client (mat-vis-client 0.6.3) ships an updated index entry
schema. py-mat's `vis.search` is now a thin forwarder to the upstream
search; ~50 lines of duplicated filter/score logic deleted.

### Changed

* **`mat-vis-client>=0.6.3`** — pin bumped from `>=0.5.0`. Default
  release tag is now `v2026.04.2`. Substrate change is transparent to
  callers; `Material.vis.textures` keeps working.
* **`pymat.vis.search` is now a forwarder** to `mat_vis_client.search`.
  Category / scalar / tier filtering and scoring are upstream's job;
  only the `tags` AND-subset post-filter stays local (upstream doesn't
  expose tags). New `tier` kwarg (default `"1k"`) reflects upstream
  semantics — entries are gated by `available_tiers`. Public signature
  is otherwise unchanged.
* **Index entry schema follows mat-vis 0.6.x** — scalars and category
  now live under `entry["mat_vis"]["category"]` and
  `entry["mat_vis"]["pbr"]["roughness"]` rather than top-level. Internal
  filters updated; users reading raw entries from `vis.search` results
  must read the nested keys.

### Internal

* Tests for the search forwarder switched from mocking the full
  `MatVisClient` to monkeypatching the imported `_client_search`
  reference — cleaner boundary, doesn't pretend to test upstream's
  filter logic (which mat-vis-client's own suite covers).

## [3.4.0] - 2026-04-20

Unblocks the build123d#1270 Materials-class adapt pass — fixes two bugs
Bernhard reported against 3.3.0 ([#88](https://github.com/MorePET/mat/issues/88), [#89](https://github.com/MorePET/mat/issues/89)) and
adds a runnable, in-CI example file that mirrors his cell-style pattern.

### Added

* **`pymat["Stainless Steel 304"]`** — module-level subscript for exact
  lookup. Matches registry key OR `Material.name` OR `grade`
  (case-insensitive, NFKC + whitespace-collapse normalization). Raises
  `KeyError` with close-match suggestions on miss, raises on ambiguity
  with candidate list. `in` operator also supported. Closes [#89](https://github.com/MorePET/mat/issues/89).
* **`pymat.search(q, *, exact=True)`** — list-returning exact variant,
  symmetric with the fuzzy form. `exact=True` now matches `grade` too
  (previously only key + name — caught by the falsify review).
* **Input normalization on all lookup paths** — `search()` and `pymat[...]`
  both apply NFKC + case-fold + whitespace-collapse, so pasted strings
  with curly quotes, non-breaking spaces, or tabs resolve cleanly.
* **`examples/build123d_integration.py`** — cell-style (`# %%`) runnable
  script showing the full build123d + py-mat integration surface.
  Wired into pytest via `tests/test_build123d_integration_examples.py`
  so every cell is exercised on every CI run. Prevents API drift from
  breaking the downstream copy-paste.

### Fixed

* **Grades inherit parent `Vis` at load time** ([#88](https://github.com/MorePET/mat/issues/88)). Before 3.4, a grade
  without its own `[vis]` TOML section landed with `source=None`, which
  made `pymat.s304.vis.source` useless for every grade and forced
  downstream consumers (build123d#1270) to walk the parent chain
  manually. The loader now deep-copies the parent's `_vis` when a grade
  has no `[vis]`, and merges TOML overrides on top when it does. Matches
  the existing `_add_child` property-inheritance pattern. Runtime mutation
  semantics: changes on a child don't propagate to parent (or vice versa)
  — documented, intentional.

### Internal

* **`Vis.merge_from_toml(base, vis_data)`** — new classmethod for the
  loader's partial-override path. Handles the "grade specifies only
  `roughness=0.7`, inherit everything else" case that
  `Vis.from_toml` (pure constructor) couldn't express.
* **`search.py`**: new `_normalize()` helper, new `exact=True` path,
  grade added to exact-match targets. 25 new tests across
  `tests/test_lookup.py` + fuzzy regression coverage.
* **`tests/test_vis_inheritance.py`** — 21 tests pinning inheritance,
  isolation (child mutations don't touch parent), `merge_from_toml`
  unit coverage, cache-invalidation-on-identity-change, and end-to-end
  "Bernhard's workaround no longer needed".
* Falsify review documented at [py-mat#88](https://github.com/MorePET/mat/issues/88)
  — original deep-copy-at-access design was refuted by three orthogonal
  reviewers; final load-time deep-copy-with-merge design was chosen to
  match existing `_add_child` convention.

## [3.3.0] - 2026-04-19

Adds `pymat.search()` — fuzzy find over the domain library.

### Added

* **`pymat.search(query: str, *, limit: int = 10) -> list[Material]`** —
  tokenized, weighted-target fuzzy search over the full registered
  library. Complements `pymat.vis.search(...)` (visual catalog) with a
  symmetric domain-side verb.
  * Matches registry key (weight 10) > `Material.name` / `grade`
    (weight 5) > hierarchy parent names (weight 3).
  * All query tokens must match somewhere — conjunctive, so
    `pymat.search("stainless 316")` returns only grades matching both.
  * Triggers `load_all()` for exhaustive results; case-insensitive.
  * Ties broken by shorter registry key → parents rank above
    descendants when both score the same.
* **30 tests** (`tests/test_search.py`) pinning tokenization, scoring
  weights, conjunctive matching, tie-breaks, `limit=` semantics,
  across-category loading, deterministic ordering, and specific
  realistic queries (`"stainless 316"`, `"lyso ce saint"`, etc.).

## [3.2.1] - 2026-04-19

Discoverability sugar for the output adapters — motivated by the
[build123d#1270](https://github.com/gumyr/build123d/pull/1270) Materials-class
integration. Zero breaking change; existing `pymat.vis.to_gltf(material)` call
sites keep working identically.

### Added

* **`Vis.to_threejs()` / `Vis.to_gltf(*, name=None)` / `Vis.export_mtlx(out, *, name=None)`** —
  method-form sugar on `Vis`. `m.vis.<TAB>` now surfaces the three handoff
  formats. Thin delegates to the module-level adapters; same output byte-for-byte.
  ([#78](https://github.com/MorePET/mat/issues/78))
* **Adapters accept `Material` or `Vis`** — `to_gltf(obj)`, `to_threejs(obj)`,
  `export_mtlx(obj, out)` duck-type on `.vis`, so a detached `Vis()` can be
  serialized without an owning `Material`. `name=` kwarg populates the glTF /
  MTLX name field when `obj` is a plain Vis.
* **Test pins** (15 new):
  * `TestAdapterPolymorphism` — `to_*(m) == to_*(m.vis)`.
  * `TestVisAdapterMethods` — `m.vis.to_*() == to_*(m)`.
  * `TestAdapterOnDetachedVis` — full adapter path on `Vis()` with no Material.
  * Duck-typing invariant (`Vis` has no `.vis` attribute), keyword-only `name=`
    signature, and method-surface presence each dedicated-tested.
* **build123d glTF behaviour pinned** — `TestGltfMaterialPassthrough` documents
  the real state today: `apply_to()` preserves only `baseColorFactor`; direct
  `shape.material = m` reaches no glTF field at all. The tests fail the moment
  build123d#1270 lands and changes either behavior — the signal to update docs.
* **e2e test for `m.vis.mtlx.xml()`** — pins the 0.5 method shape against the
  live mat-vis CDN (skips on outage).

### Changed

* `pymat.vis.adapters` docstring and the `test_vis.py` module-shape test both
  reflect the polymorphic first-arg rename (`material` → `obj`, still
  positional-compatible).

### Architectural note

The adapter asymmetry is intentional: module-level functions for `Material → format` transforms (open/closed, easy to add new formats without touching Material/Vis), method form for operations *on* a concrete object (`MtlxSource.xml()` etc.). The new `Vis.to_*` sugar is discoverability-only — see
[mat-vis#93](https://github.com/MorePET/mat-vis/issues/93) for the architecturally-cleaner
endgame where the payload object moves into `mat-vis-client`.

## [3.2.0] - 2026-04-19

Adopts `mat-vis-client` 0.5.0 (closes [#73](https://github.com/MorePET/mat/issues/73); upstream: [mat-vis#85](https://github.com/MorePET/mat-vis/issues/85)). Also folds in the visual-regression pixel-diff framework ([#41](https://github.com/MorePET/mat/issues/41)) and infrastructure hygiene.

### Breaking

* **`mat-vis-client` floor raised to `>=0.5.0`.** 0.4.x is no longer supported. See [docs/migration/v2-to-v3.md](docs/migration/v2-to-v3.md#31--32-mat-vis-client-05-adoption) for the cheat sheet. The single user-visible surface change is `material.vis.mtlx.xml` → `material.vis.mtlx.xml()` (property → method, to match the JS/Rust reference clients and make the network cost explicit).

### Changed

* **Migrated internal `_get_client` → `get_client`** ([mat-vis#84](https://github.com/MorePET/mat-vis/issues/84)). The public accessor lands in 0.5.0; py-mat no longer reaches past the underscore. A try/except fallback keeps 0.4.x importable during the floor transition, now moot with the pin bump.
* **Test flake-guard `_skip_on_upstream_outage` catches typed `MatVisError` subclasses** (`HTTPFetchError`, `NetworkError`) alongside raw `urllib.error.HTTPError`. Two new tests pin the typed paths.
* **Docstrings refreshed** for `.mtlx.xml()` in `core.py` + `_model.py` (class + property docs). py-mat code never called `.xml` directly — the change only bites downstream consumers who copied the old form.

### Added

* **`tests/_visual_compare.py`** — PIL-based RMS pixel-diff comparator with a `MAT_VIS_UPDATE_BASELINES=1` regeneration mode. Closes the last two checkboxes on [#41](https://github.com/MorePET/mat/issues/41) (baselines + tolerance threshold). Absent baseline → soft-skip with a clear regen instruction; framework is usable without a pre-generation ritual.
* **`tests/test_visual_compare.py`** — 12 unit tests for the comparator (within/beyond tolerance, size mismatch, missing-baseline skip, update-mode write, per-test tolerance override). Runs without Playwright.
* **`.github/workflows/visual-regression.yml`** — adds `update_baselines` `workflow_dispatch` input that flips the env so the run produces fresh baselines in the artifact instead of comparing.
* **`tests/baselines/README.md`** — documents regeneration workflow (local + CI-artifact path) and tolerance rationale.

### Fixed

* **e2e tests soft-skip when the mat-vis index returns empty**. `test_search_and_fetch` + `test_discover_finds_candidates` used to hard-assert `len(results) > 0`, which fires when a fresh CI runner has no seeded indexes. They now `pytest.skip` with a clear reason; the follow-on fetch/PNG assertions stay hard.

### Internal

* `.gitignore` excludes `.claude/` (Claude Code session state) and `examples/output/` (ad-hoc script output).

### Migration

See [docs/migration/v2-to-v3.md § 3.1 → 3.2](docs/migration/v2-to-v3.md#31--32-mat-vis-client-05-adoption).

## [3.1.2] - 2026-04-19

Post-3.1 audit follow-ups ([milestone 1](https://github.com/MorePET/mat/milestone/1)).
Three parallel agents reviewed the 3.1 + 3.1.1 surface from different angles
(DX, API good-practice checklist, adversarial); this release addresses the
13 issues they filed.

### Fixed

* **Dropped the misleading `from mat_vis_client import adapters` re-export** (#59). `pymat.vis.adapters` now unambiguously resolves to the local submodule (Material-accepting signatures). A regression test pins `adapters.__name__ == "pymat.vis.adapters"` and the one-param signature.
* **Renamed `Vis.get(field, default)` → `Vis.get(name, default)`** (#60) to stop shadowing `dataclasses.field` imported at module scope. Signature test pins the rename.
* **`vis.source = vis.source` no longer clears the texture cache** (#64). `__setattr__` now short-circuits when the incoming value equals the current one — `vis.finish = vis.finish` is also a cache-safe no-op now.
* **`dataclasses.replace(vis, source="new")` no longer inherits stale cache** (#63). Added `__post_init__` that zeros `_textures` + `_fetched`; pickle round-trip still preserves cache because pickle goes through `__dict__.update`, not `__init__`.
* **`Vis.has_mapping` now requires `tier is not None`** (#67). An explicit `vis.tier = None` un-maps the Vis so delegates fail at the gate rather than downstream in the client.

### Added

* **`Vis._identity_args()` helper** (#65) returning `(source, material_id, tier)`. `.mtlx`, `.channels`, `.materialize`, and `_fetch` all route through it — consistent call-site shape so adding new delegates doesn't drift.
* **`Vis.set_identity(*, source=, material_id=, tier=)`** (#69) — atomic multi-field identity update with a single cache invalidation. `Material(vis={"source": ..., "material_id": ...})` constructor path routes identity through this so the material is never observed in a half-assigned state.
* **Round-trip tests** (#63): `copy.deepcopy`, `pickle.dumps/loads`, `dataclasses.replace(vis, ...)`. Pins the current correct-by-construction behavior so a future refactor can't silently regress any of them.
* **Thread-safety race reproducer test** (#72). Deterministically exhibits the documented two-thread double-fetch race by gating the mock client with `threading.Event`s. Pins the docstring claim — any future "look, we fixed it" removal of the warning needs to make this test go RED first.
* **`_fetched` equality test pinned independently of `_textures`** (#62), using `object.__setattr__` to bypass the invalidation hook. Guards against a future `field(compare=False)` regression on one field without the other.
* **`Vis.__post_init__`** zeros the lazy texture cache after every `@dataclass` construction. See #63 above for rationale.

### Changed

* **`Vis.discover()` is now an intentional ADR-0002 exception**, called out in a new section of the ADR. It's a tag-aware convenience wrapper (renames `metallic → metalness`, widens scalars to ranges, optionally mutates via `auto_set`) — translation layer behavior Principle 2 otherwise rejects, kept for ergonomics. Any *second* wrapper on `Vis` re-triggers the ADR conversation.
* **`Vis.source_id` is no longer described as "deprecated"** (#68). It's a read-only convenience property (joined `"source/material_id"`) useful for logs + CLI output. The setter raising `AttributeError` remains the breaking signal for write attempts.
* **`.channels` docstring clarifies the cache asymmetry with `.textures`** (#70). `.channels` reads from the client's in-memory rowmap (cheap, shared across instances); `.textures` caches per-instance because the payload is large PNG bytes.
* **Cross-referenced docstrings** (#71) so readers landing on either `pymat.vis.client()` (module function) or `material.vis.client` (property) find the other. Same singleton, two entry points.
* **Strengthened two weak tests** from the 3.1.1 red/green pass. `test_init_does_not_trip_invalidation` (#61) replaced with two tests that actually exercise the guard's invariant. Previous form passed even when the guard was deleted.

### Internal

* Filed [mat-vis#84](https://github.com/MorePET/mat-vis/issues/84) asking for `mat_vis_client._get_client` → `get_client` rename. Until that lands, py-mat reaches into the underscore symbol from six property bodies.

## [3.1.1] - 2026-04-19

### Fixed

* **Identity mutation now invalidates the lazy texture cache.** Assigning `vis.source`, `vis.material_id`, or `vis.tier` after a fetch populated `_textures` silently left the old bytes in place — only `.finish = ...` cleared the cache. Now any identity-field assignment triggers cache invalidation via `Vis.__setattr__`. Guarded against the dataclass `__init__` so construction doesn't trip the clear.
* **`Vis` equality no longer depends on cache state or `_finish` label.** Two `Vis` objects with the same identity + scalars now compare equal regardless of whether one has been lazy-fetched. Fixed by adding `field(compare=False, repr=False)` to `_textures`, `_fetched`, and `_finish`.
* `pymat.vis.adapters._extract_textures` — use `.has_mapping` instead of `source_id is None` (the string-concatenating convenience property; `has_mapping` is the clearer intent).
* Stale docstrings: `Vis` class docstring no longer claims `.source` is a MtlxSource (it's `.mtlx`); `_MaterialInternal.vis` docstring updated for the 3.1 two-field identity; `CONTRIBUTING.md` TOML template no longer shows the 3.0 `[pbr]` section or slashed-string finishes (new contributors copying it would produce TOMLs that raise on load).

### Added

* **`pymat.vis.to_threejs` / `to_gltf` / `export_mtlx` re-exported at top level.** Consumer `from pymat.vis import to_threejs` now works — previously they had to reach for `pymat.vis.adapters.to_threejs`, which was a dead-end in tab completion. `Vis.__doc__` now points at `pymat.vis.to_threejs(material)` as the main cross-tool handoff.
* **`FinishEntry` TypedDict** — types `Vis.finishes` as `dict[str, FinishEntry]` for `mypy`-friendly consumer code.
* `ResolvedChannel.has_texture` is now a derived `@property` (from `texture is not None`), removing the chance of representing the nonsense state `has_texture=True, texture=None`.
* Docstrings on `.textures`, `.channels`, `.mtlx` call out that first access performs network IO (blocking). Class-level note on thread-safety: `Vis` is not thread-safe per-instance; the shared `MatVisClient` is read-safe.
* New test classes `TestIdentityInvalidation` (5 cases) and `TestVisEquality` (2 cases) pin the bug-fix invariants with red/green coverage.

### Changed

* `Vis.base_color` typed as `tuple[float, float, float, float] | None` (was bare `tuple`); `Vis.emissive` typed as `tuple[float, float, float] | None`. No runtime change — just honest type hints for consumers.
* `Vis` class docstring expanded with a Thread safety section and a pointer to `pymat.vis.to_threejs`.

### Upstream

* Filed [mat-vis#84](https://github.com/MorePET/mat-vis/issues/84) asking for `mat_vis_client._get_client` → `get_client` rename. py-mat reaches into the underscore symbol from six property bodies; a public rename tightens the ADR-0002 "client exposed, not wrapped" contract.

## [3.1.0] - 2026-04-18

### Breaking

* **`Vis.source_id: str` split into `Vis.source: str` + `Vis.material_id: str`.** Matches `mat-vis-client`'s `(source, material_id, tier)` positional-arg shape end-to-end — no more `.split("/")` at every delegation site. `source_id` remains as a **read-only** convenience property returning `f"{source}/{material_id}"`; **assignment raises `AttributeError`**. Codified in [ADR-0002](docs/decisions/0002-vis-owns-identity-client-exposed.md).
* **TOML `[<material>.vis.finishes]` values are now inline tables.** The 3.0 slashed-string form (`brushed = "ambientcg/Metal012"`) raises `ValueError` on load. The 3.1 form:

  ```toml
    [stainless.vis.finishes]
    brushed = { source = "ambientcg", id = "Metal012" }
    polished = { source = "ambientcg", id = "Metal049A" }
    ```

  One-shot migrator ships at `scripts/migrate_toml_finishes.py`. Bundled TOMLs have been migrated. No deprecation cycle — consistent with the 3.0 PBR→vis stance.
* `Vis.finishes` value type changed from `dict[str, str]` (slashed) to `dict[str, dict[str, str]]` (`{"source": ..., "id": ...}`).

### Added

* **ADR-0002** — *`Material.vis` owns identity + scalars; `mat-vis-client` is exposed, not wrapped.* Codifies three principles (identity/scalars on `Vis`; client exposed not wrapped; material-keyed delegation sugar only), the ownership test for future API questions, and the rationale for the two-field split above.
* **Delegation sugar properties on `Vis`** — thin delegates that pre-fill `(source, material_id, tier)` from the material's identity:
  * `material.vis.mtlx` → `MtlxSource` (lazy MaterialX accessor; `.xml`, `.export(path)`, `.original`)
  * `material.vis.client` → the shared `MatVisClient` singleton (escape hatch for tier enumeration, cache management, discovery)
  * `material.vis.channels` → texture channel names for this material at this tier
  * `material.vis.materialize(out)` → PNG dump to disk
* `Vis.has_mapping` property — replaces `if vis.source_id is not None:` sniffs.
* `scripts/migrate_toml_finishes.py` — idempotent line-oriented rewriter for `[vis.finishes]` blocks. Supports `--check` and `--diff`.

### Changed

* `scripts/enrich_vis.py` — now emits 3.1 inline-table finish syntax. Also fixes a pre-existing bug where it wrote `default = "..."` inside `[vis.finishes]` (which collides with `[vis].default` semantics, per the design-review that informed ADR-0002).
* `tests/test_toml_integrity.py::test_vis_finishes_use_valid_source_ids` → `test_vis_finishes_have_valid_shape`. The single over-permissive slashed-string regex is replaced with two per-field regexes (`_SOURCE_RE` lowercase-dashed, `_MATERIAL_ID_RE` allows uppercase + dots) — catches malformed fields that the old combined regex couldn't distinguish.

## [3.0.0](https://github.com/MorePET/mat/compare/v2.1.1...v3.0.0) - 2026-04-18

### Breaking

* **Removed `material.properties.pbr` / `PBRProperties`.** All PBR scalars (`base_color`, `metallic`, `roughness`, `ior`, `transmission`, `clearcoat`, `emissive`) live on `material.vis` now. See [docs/migration/v2-to-v3.md](docs/migration/v2-to-v3.md) for the full rename table.
* **Removed `Material(pbr={...})` kwarg.** Use `Material(vis={...})` instead — same shape.
* **Removed `[<material>.pbr]` TOML section.** The loader raises `ValueError` on it. Bundled TOMLs already use `[<material>.vis]`; external TOMLs need to rename the block.
* **Removed legacy texture-path fields** (`normal_map`, `roughness_map`, `metallic_map`, `ambient_occlusion_map`) from what was `PBRProperties`. Use `material.vis.textures["color"|"normal"|"roughness"|…]` — lazy-fetched bytes from mat-vis.
* **Removed `PBRProperties` from `pymat` top-level imports**.
* **`mat-vis-client` floor raised to `>=0.4.0`.** Users with a warm `mat-vis-client` 0.2.x cache need to run `mat-vis-client cache clear` once — the 0.3.x manifest format requires `schema_version`. See the [v2-to-v3 migration guide](docs/migration/v2-to-v3.md#mat-vis-client-upgrade) for details.
* Internal: `Material._sync_vis_to_pbr()` deleted (the back-compat shim that kept `.vis` and `.properties.pbr` in sync). `AllProperties` no longer has a `pbr` field or property.
* No 2.3 deprecation-cycle release was shipped. The rationale is in [issue #40](https://github.com/MorePET/mat/issues/40).

### Added

* `pymat.vis.search()` now accepts a `tags=[...]` parameter that filters the index by tag-subset. Tag matches (`brushed`, `silver`, `oak`, `concrete`) produce far tighter vis assignments than category-alone — the previous category-only heuristic was effectively random.
* `pymat.vis.client()` factory exposes the lazy-initialized `MatVisClient` singleton. Future-proofs against new methods added upstream — any new `MatVisClient` capability is usable via `vis.client().new_method(...)` without a py-mat release.
* Curated `[vis.finishes]` mappings for 33 materials covering metals (stainless, aluminum, copper, titanium, brass, tungsten, lead), plastics (peek, delrin, ultem, ptfe, nylon, pla, abs, petg, tpu, vespel, torlon, pctfe, pmma, pe, pc), ceramics (alumina, zirconia, sic, macor, shapal, beryllia, yttria), electronics (copper_pcb, solder), and scintillators (plastic_scint). PLA and ABS carry full color variants (white/black/red/blue/green) matching 3D-printed reality.
* `_CATEGORY_BASES["ceramics"]` extended with `sic`, `shapal`, `beryllia`, `yttria` — they existed in `ceramics.toml` but never appeared in the catalog index.
* `scripts/enrich_from_wikidata.py` — cross-checks `density` + `melting_point` of base metals and plastics against Wikidata (CC0, no auth, SPARQL). Normalizes units (g/cm³ ↔ kg/m³, K ↔ °C) and flags relative divergence >5%. First run surfaced a Wikidata data-quality issue (tungsten listed as 7.2 g/cm³).
* `scripts/requirements-curation.txt` — isolates curation-time deps (`requests`) from runtime deps.
* `.github/workflows/visual-regression.yml` — runs the headless Three.js render tests on PRs touching `src/pymat/vis/**` or the adapter/test/HTML files. Installs Chromium via `playwright install --with-deps` and uploads rendered `.png` files + adapter JSON as artifacts.
* New tests covering the previously-untested vis.search paths: tag-subset filter, roughness/metalness range filters, scoring by scalar distance, source-iteration error swallowing, and the `vis.client()` factory. Brings `src/pymat/vis/__init__.py` from 75% to 100% line coverage.
* Catalog regenerated with 33 material thumbnails (128px, pre-baked from mat-vis's thumbnail tier).

### Changed

* `scripts/enrich_vis.py` walks the `Material._children` hierarchy top-down instead of the flat `load_all()` dict. Emits correct dotted TOML paths (`solder.Sn63Pb37` not bare `Sn63Pb37`) and skips descendants of already-mapped bases. Proposal count dropped from 40 (noisy) to 6 (all legitimate gaps).
* `CONTRIBUTING.md` — added a Curation tools table (enrich_vis, enrich_from_wikidata, generate_catalog), a step-by-step curation workflow, and an inline-comment provenance convention (`# density: Wikidata Q663, CC0`) so source attribution survives TOML reformatting.
* `tests/test_e2e_vis.py::test_toml_material_with_vis_mapping` loosened — no longer pins the polished finish to a specific ambientcg id; just verifies the id changes and stays within ambientcg/Metal*.

## [2.1.1](https://github.com/MorePET/mat/compare/v2.1.0...v2.1.1) (2026-04-18)

### Fixed

* **ci:** correct release-please extra-file type and manifest baseline ([#46](https://github.com/MorePET/mat/issues/46)) ([30208d0](https://github.com/MorePET/mat/commit/30208d0477a1c36410565a25ff50a3aab581203c)), closes [#43](https://github.com/MorePET/mat/issues/43)

## [2.1.0] - 2026-04-15

### Added

* `Material.molar_mass` computed `@property`, parsed from `self.formula` via a new local `pymat.elements.ATOMIC_WEIGHT` table that mirrors `rs-materials` for Python ↔ Rust parity. Supports fractional stoichiometry (`Lu1.8Y0.2SiO5`) and strips dopant suffixes (`LYSO:Ce` → `LYSO`).
* `Material.molar_mass_qty` — Pint-wrapped companion accessor following the existing `*_qty` pattern on other properties.
* `pymat.elements` module with `ATOMIC_WEIGHT`, `parse_formula()`, and `compute_molar_mass()`.
* Python 3.10 support via `tomli` shim in `src/pymat/loader.py`. Contributed by @bernhard-42 in [#6](https://github.com/MorePET/mat/pull/6), our first outside contribution.
* `Python :: 3.13` classifier.
* `docs/decisions/` — ADR infrastructure (Architectural Decision Records). First entry: `0001-derived-chemistry-properties-live-on-material.md` documents why derived chemistry properties live on `Material` as computed `@property` accessors rather than inside a new property group.

### Changed

* `requires-python` relaxed from `>=3.11` to `>=3.10`.
* `build123d` / `dev` / `all` extras now carry environment marker `python_version<'3.13'` so `pip install py-materials[build123d]` on Python 3.13+ silently drops `build123d` instead of erroring on missing `cadquery-ocp` / `vtk` wheels. The core library works on 3.13+; only the optional visualisation path is gated.
* `enrich_from_periodictable` docstring rewritten: now explicitly states that compound density is **not** derivable from periodictable (only pure elements have it). The code path is unchanged — it was already a no-op for compounds — but the previous docstring promised behavior that never worked. Use `enrich_from_matproj` for compound density instead.
* `enrich_from_periodictable` uses `logger.warning` for invalid formulas instead of `print`.
* `ImportError` in enrichers is now properly chained via `raise ... from e`.

### Fixed

* `src/pymat/__init__.py` `__version__` synced to `2.1.0` (was stuck at `2.0.4` after the 2.0.5 release — the file had never been updated alongside `pyproject.toml`).
* `uv.lock` regenerated for the `py-mat` → `py-materials` package rename from `cf4db36`. CI had been silently broken on `uv sync --frozen` since the rename because the lockfile still referenced the old package name; this PR makes `--frozen` usable again.
* Three latently-broken tests in `tests/test_enrichers.py` rewritten to check the behavior that actually works (composition extraction + computed molar mass via `Material.molar_mass`). Previously they were marked `xfail(strict=True)` as a stopgap; they are now proper passes.

### Infrastructure (not user-facing)

* Adopted the vigOS `dev` / `main` branching convention with GitHub rulesets. `main` and `dev` both require PRs with passing CI; force-push and deletion blocked; `commit-action-bot` and `vig-os-release-app` plus org/repo admins are in the bypass list.
* CI matrix expanded to Python 3.10 / 3.11 / 3.12 / 3.13, all with `--all-extras`. `build123d` installs on 3.10–3.12 and silently drops on 3.13+ via the environment marker.
* New `Rust (mat-rs)` PR-CI gate running `cargo fmt --check`, `cargo clippy -D warnings`, and `cargo test`. Previously the crate only ran in `release-rs-materials.yml` on tag push, so broken Rust changes could land undetected.
* `.typos.toml` added: ignores single/double-letter chemical element symbols and the `Macor` product name. Without this, the `typos` pre-commit hook would auto-"correct" `Nd` (Neodymium) → `And` in `mat-rs/src/elements.rs`, `Macor` (Corning brand) → `Macro` in the README + CHANGELOG + ceramics.toml, and similar damage across the repo.
* `sync-main-to-dev.yml` conflict detection switched from `git merge --no-commit --no-ff` to `git merge-tree --write-tree`. The old approach reported false-positive conflicts on degenerate merges (one side an ancestor of the other — which happens after every `dev → main` PR).
* Template refresh: bumped `github/codeql-action` pins in `codeql.yml` + `scorecard.yml`, bumped `actions/create-github-app-token` v2 → v3 in `sync-issues.yml`, bumped `vig-os/commit-action` v0.1.5 → v0.2.0 with `MAX_ATTEMPTS: "3"`.
* Dependabot security updates applied: `requests` 2.32.5 → 2.33.0 (CVE-2026-25645), `pillow` 12.1.1 → 12.2.0, `pygments` 2.19.2 → 2.20.0, `pytest` 9.0.2 → 9.0.3.
* `RELEASE_PROCESS.md` and `TEMPERATURE_UNITS_IMPLEMENTATION.md` rewritten to satisfy `pymarkdown` MD031 (upstream has a known fixer bug with fenced code blocks nested in list items — tracked in jackdewinter/pymarkdown#1568, fix merged but unreleased).

## [rs-materials 0.2.0] - 2026-03-25

### Added
* `MaterialDb::builtin()` — zero-config constructor with all TOML data embedded via `include_str!()`
* No external data directory needed when used as a crates.io dependency

## [rs-materials 0.1.0] - 2026-03-25

### Added
* Initial Rust crate for material database and formula parsing
* `MaterialDb::open(path)` — loads all 7 TOML category files with property inheritance
* `parse_formula()` — fractional stoichiometry support (e.g. `Lu1.8Y0.2SiO5`)
* `formula_to_mass_fractions()`, `mass_to_atom_fractions()`, `atom_to_mass_fractions()`
* `Material` struct with density, formula, composition, `OpticalProperties`
* `Send + Sync` for `Arc` sharing in multi-threaded transport engines
* Separate release workflow triggered on `rs-materials/v*` tags

## [2.0.4] - 2025-01-08

### Fixed
* **Fixed plastics.toml** to use explicit `*_value` and `*_unit` format for all properties
  * Eliminates "No unit specified" warnings on import

## [2.0.3] - 2025-01-08

### Fixed
* **Added explicit `transmission` to all PBR sections** in TOML data files
  * Metals, electronics: `transmission = 0.0` (opaque)
  * Plastics: opaque except PMMA (0.9) and PC (0.85)
  * Ceramics: opaque except glass (0.9) and BK7 (0.95)
  * Gases, liquids, scintillators: already had correct transparency values
* **Added transparency tests** for `apply_to()` to verify alpha is correctly derived from transmission

## [2.0.2] - 2025-01-08

### Fixed
* **Added `build123d` to dev dependencies** - enables running build123d integration tests
* **Fixed test case sensitivity** - path assertions now match TOML key casing (e.g., `s316L`)

## [2.0.1] - 2025-01-08

### Fixed
* **Corrected alpha calculation from transmission** in `apply_to()`
  * Alpha is now correctly calculated as `1 - transmission` (not `transmission`)
  * `transmission=0.0` (opaque) → `alpha=1.0`
  * `transmission=0.9` (90% transparent) → `alpha=0.1`
* **Simplified color assignment logic** - removed confusing fallback to `base_color[3]`

## [2.0.0] - 2025-01-08

### BREAKING CHANGES
* **Unit-aware TOML format**: All material data files now use explicit `*_value` and `*_unit` pairs
  * Example: `density = 8.0` → `density_value = 8.0` + `density_unit = "g/cm^3"`
  * This enables proper unit tracking and conversion via Pint
* **Pint dependency required**: `pint>=0.20` is now a required dependency
* **Updated all TOML data files** to use the new explicit unit format for consistency
* **Property dataclasses now include `*_unit` fields** for all unit-aware properties

### Added
* **Unit-aware properties with Pint integration**
  * All physical properties now have corresponding `*_qty` accessors returning Pint Quantities
  * Example: `material.properties.mechanical.density_qty` returns `Quantity(8.0, 'g/cm^3')`
  * Enables automatic unit conversion: `density_qty.to('kg/m^3')`

* **Temperature-dependent property calculations**
  * `thermal.thermal_conductivity_at(temp)` calculates k at given temperature
  * Uses reference temperature and linear coefficient for interpolation
  * Example: `k_at_100c = thermal.thermal_conductivity_at(373.15 * ureg.kelvin)`

* **Standard units module** (`pymat.units`)
  * Exports `ureg` (Pint UnitRegistry) for unit-aware calculations
  * Defines `STANDARD_UNITS` mapping for default units

* **Automatic PBR property defaulting from optical properties (DRY principle)**
  * `pbr.ior` now defaults to `optical.refractive_index` if not explicitly set
  * `pbr.transmission` now defaults to `optical.transparency / 100.0` if not explicitly set

* **Enhanced build123d transparency support**
  * `apply_to()` now properly applies `pbr.transmission` to build123d shape color alpha channel

### Changed
* All TOML data files updated to explicit unit format for v2.0.0 compatibility
* Property classes now include `*_unit` fields with sensible defaults
* Loader handles both legacy (single value) and new (value/unit pair) formats
* PBR properties now derive sensible defaults from optical (physics) properties

### Technical Details
* All 7 TOML data files (metals, plastics, ceramics, scintillators, electronics, liquids, gases) updated
* Backward compatibility: loader will auto-assign standard units for legacy format with warning
* Unit-aware `*_qty` properties return `None` if base value is `None`
* Temperature calculations use Kelvin internally to avoid Pint offset unit issues

## [1.1.0] - 2025-01-08

### Added
* **Automatic PBR property defaulting from optical properties (DRY principle)**
  * `pbr.ior` now defaults to `optical.refractive_index` if not explicitly set
  * `pbr.transmission` now defaults to `optical.transparency / 100.0` if not explicitly set
  * Eliminates redundancy while preserving ability to override for visualization purposes

* **Enhanced build123d transparency support**
  * `apply_to()` now properly applies `pbr.transmission` to build123d shape color alpha channel
  * Converts transmission (0-1 scale) directly to RGBA alpha for correct visualization
  * Fallback to `base_color` alpha if transmission not used
  * Ensures consistent transparency behavior across all material types

### Changed
* PBR properties now derive sensible defaults from optical (physics) properties
* build123d color assignment now includes transparency from `pbr.transmission`
* Material initialization order: explicit properties first, then apply defaults
* Better separation of concerns: physics drives rendering unless explicitly overridden

### Technical Details
* Defaulting logic in `Material.__post_init__()` checks for default values (ior==1.5, transmission==0.0)
* Only applies defaults when values are at defaults, preserving explicit overrides
* `apply_to()` logic refactored for clearer transparency handling
* All existing tests pass, new features verified with comprehensive tests

## [1.0.0] - 2025-01-08

### BREAKING CHANGES
* Material constructor now accepts property groups as keyword arguments (mechanical={}, thermal={}, optical={}, pbr={}, etc.)
* Clearer separation: **Optical properties** (physics/measured) are now separate from **PBR properties** (visualization/rendering)
* `density` and `color` remain as convenience parameters for backward compatibility
* Manual `__init__` approach replaced with `@dataclass` + comprehensive `__post_init__` handling

### Added
* Property group kwargs in Material constructor for all property domains
* Auto-generated README from integration tests (doc-as-tested-code paradigm)
* Comprehensive test suite `test_readme_examples.py` with 40+ examples
* README generator script (`scripts/generate_readme.py`)
* README template with clear documentation (`docs/README_TEMPLATE.md`)
* Improved docstrings clarifying optical (physics) vs PBR (visualization) distinction
* Full documentation of constructor usage patterns

### Changed
* Material constructor is now more flexible and discoverable
* All property groups can be set during initialization
* Better separation of concerns between physics and visualization properties
* Improved error handling in `apply_to()` method (already in v0.1.2)

### Documentation
* Comprehensive README generated from tested examples
* Clear examples for all major features
* Property group usage patterns documented
* Material category overview

## [0.1.2] - 2025-01-08

### Added
* Comprehensive error handling in `Material.apply_to()` method
* Support for applying materials to any object (not just build123d Shapes)
* New test suite `test_apply_to.py` with error handling tests
* Graceful fallback for non-Shape objects (only sets `.material` attribute)

### Changed
* `apply_to()` now works with custom objects, setting only the `.material` attribute
* Better error messages for immutable objects with helpful messages
* Type hints updated to use `TypeVar` for generic object support

### Fixed
* No longer crashes when applying material to objects without `volume` or `color` attributes
* Proper TypeError raised for immutable objects with helpful messages

## [0.1.1] - 2025-01-08

### Added
* **Gases category** with common gases and cryogenic liquids
* Air, Nitrogen (N2), Oxygen (O2), Argon, CO2, Helium, Hydrogen, Neon, Xenon, Methane
* Cryogenic variants: Liquid Nitrogen, Liquid Helium, Dry Ice
* Vacuum material (for reference)
* Properties at STP (20°C, 1 atm) by default
* Use `factories.air(temp, pressure)` for temperature/pressure-dependent properties

### Changed
* Updated README with gases category
* Added gases to material registry

## [0.1.0] - 2025-01-08

### Added
* Initial release of hierarchical material library
* **Core Features**:
  * Chainable material hierarchy (grades, tempers, treatments, vendors)
  * Property inheritance through hierarchy
  * Lazy loading of material categories
  * TOML-based material definitions
  * build123d integration with `apply_to()` and automatic mass calculation
  * PBR rendering properties for visualization

* **Material Categories**:
  * **Metals**: Stainless steel (304, 316L, 17-4 PH), Aluminum (6061, 7075, 2024), Copper (OFHC), Tungsten, Lead, Titanium, Brass
  * **Scintillators**: LYSO (Ce-doped, vendor variants), BGO, NaI(Tl), CsI (Tl, Na), LaBr3, PWO, Plastic scintillators
  * **Plastics**: PEEK, Delrin, Ultem, PTFE, ESR (3M Vikuiti), Nylon, PLA, ABS, PETG, TPU, Vespel, Torlon, PCTFE, PMMA, PE (HDPE, LDPE, UHMWPE), PC
  * **Ceramics**: Alumina (99.5%, 99.9%), Macor, Zirconia, Glass (borosilicate, fused silica, BK7), Beryllia, Yttria
  * **Electronics**: FR4, Rogers (4350B), Kapton, Copper PCB (1oz, 2oz, gold-plated), Solder (Sn63Pb37, SAC305), Ferrite, Epoxy potting
  * **Liquids**: Water (20°C default), Heavy Water (D2O), Mineral Oil, Glycerol, Silicone Oil, Ice

* **Property Groups**:
  * Mechanical: density, Young's modulus, yield strength, hardness, etc.
  * Thermal: melting point, thermal conductivity, expansion coefficient
  * Electrical: resistivity, conductivity, dielectric constant
  * Optical: refractive index, transparency, light yield (scintillators)
  * PBR: base color, metallic, roughness (for visualization)
  * Manufacturing: machinability, printability, weldability
  * Compliance: RoHS, REACH, food-safe, biocompatible
  * Sourcing: cost, availability, suppliers

* **Advanced Features**:
  * `periodictable` integration for formula-based property enrichment
  * Factory functions for temperature-dependent materials:
    * `water(temperature_c)` - water at specific temperature (0-100°C)
    * `air(temperature_c, pressure_atm)` - air at specific conditions
    * `saline(concentration_pct, temperature_c)` - saline solutions
  * Direct material access via registry
  * Full pytest test suite

* **Documentation**:
  * Comprehensive README with usage examples
  * Release process documentation with `latest` tag pattern
  * MIT License

### Technical Details
* Built with `hatchling` for easy installation
* Compatible with `uv` package manager
* Requires Python >= 3.11
* Optional dependencies: `periodictable`, `pymatgen`, `build123d`

---

## Release Notes

### Version Numbering
This project uses [Semantic Versioning](https://semver.org/):
* **MAJOR** version for incompatible API changes
* **MINOR** version for new features (backward compatible)
* **PATCH** version for bug fixes (backward compatible)

### Installation

```bash
# Install latest release
uv add git+https://github.com/MorePET/py-mat.git@latest

# Install specific version
uv add git+https://github.com/MorePET/py-mat.git@v2.0.1
```

### Links
* **GitHub**: https://github.com/MorePET/py-mat
* **Issues**: https://github.com/MorePET/py-mat/issues

[2.0.1]: https://github.com/MorePet/py-mat/compare/v2.0.0...v2.0.1
[2.0.0]: https://github.com/MorePet/py-mat/compare/v1.1.0...v2.0.0
[1.1.0]: https://github.com/MorePet/py-mat/compare/v1.0.0...v1.1.0
[1.0.0]: https://github.com/MorePet/py-mat/compare/v0.1.2...v1.0.0
[0.1.2]: https://github.com/MorePet/py-mat/compare/v0.1.1...v0.1.2
[0.1.1]: https://github.com/MorePet/py-mat/compare/v0.1.0...v0.1.1
[0.1.0]: https://github.com/MorePet/py-mat/releases/tag/v0.1.0
