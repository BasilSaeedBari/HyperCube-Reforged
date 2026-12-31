# AGENTS.md — HyperCube Reforged

Start here when working in this repository. Keep edits scoped, check ground truth before quoting numbers, keep the original HyperCube baseline intact, and keep third-party exclusions untracked.

## Start Order & Context Pointers

1. **Parts, licences, parameters, interfaces:** read [`manifest/parts.yaml`](manifest/parts.yaml) before editing, moving, or referencing any part.
2. **As-built assembly status, `APPROX`/`EST` items, overlaps, deferred-STEP note:** read [`cad/assembly/README_APPROX_AND_OPEN.md`](cad/assembly/README_APPROX_AND_OPEN.md).
3. **Human overview, original HyperCube file map, Reforged workspace, roadmap:** read [`README.md`](README.md).
4. **Latest append-only engineering handoffs (`docs/agent_context/`):**
   - [`docs/agent_context/Mandrel_Context.md`](docs/agent_context/Mandrel_Context.md) — native parametric `.sc` rebuilds (`cad/parametric/`), relinked `HyperCube_AsBuilt.sc` (`49/49` links, `55` route anchors, full Master Handoff Addendum).
   - [`docs/agent_context/Vernier_Context.md`](docs/agent_context/Vernier_Context.md) — metrology & spec audit for all `34` STLs (`docs/design_specs/`).
5. **Part measurement specs & drawings:** read [`docs/design_specs/README.md`](docs/design_specs/README.md) before modifying or inspecting original STL geometry.
6. **Legacy reverse-engineering docs (`docs/`):** consult `docs/BOM.csv`, `docs/parts/*.md`, `docs/data/*.json`, `docs/OpenQuestions.md`, `docs/PlayReferenceAnalysis.md` for history; `cad/assembly/README_APPROX_AND_OPEN.md` supersedes `docs/Assembly.md` and `docs/Verification.md` where they conflict.
7. **Historical session logs (`archive/agent_context/`):** archival only, never current state.

## Source-of-Truth Hierarchy

1. Confirmed physical measurements from the user
2. Actual `.sc` / `.stl` geometry on disk (note `.sc` is primary during active design; `.step` exports in `cad/assembly/` are pre-relink snapshots)
3. `manifest/parts.yaml` and `cad/assembly/README_APPROX_AND_OPEN.md`
4. `docs/agent_context/Mandrel_Context.md`, `Vernier_Context.md`, and `docs/design_specs/`
5. `docs/` legacy measurement data and datasheets
6. Reference photos (`references/photos/my_printer/`)
7. `archive/agent_context/` (historical only)

## Conventions

- **Original baseline vs. Reforged Edition:**
  - Original HyperCube history lives in `original/`, `cad/assembly/`, `cad/parametric/`, `cad/as_built/`, and `archive/`. Preserve it intact for comparison.
  - All new **Reforged Edition** redesigns go inside **`reforged/`** (`assembly/`, `parts/`, `exports/`, `docs/`).
- **`.sc`-first policy:** Do not regenerate large `.step` exports until final publish; share and validate `.sc` files during active design.
- **Coordinate system (mm, right-handed):** `[0, 0, 0]` = bottom-front-left outer corner of the **bare 2020 frame** (excluding `3-way-2020` 5 mm wrap); `+X` right, `+Y` rear (Z rods, leadscrew, XY idlers, RAMPS, extruder), `+Z` up.
- **Frame parameters ≠ build volume:** `frame_w = 380 mm`, `frame_d = 343 mm`, `frame_h = 350 mm` are **bare outer 2020 dimensions**. Do not treat them as printable bed/volume dimensions.
- **Tags:** `CAD` (from `.sc`/`.step`), `STL` (measured mesh), `DIM` (user/datasheet/config), `STD` (standard spec), `EST` (estimated, needs physical check), `APPROX` (simplified stand-in solid), `UNKNOWN`.

## Hard Guardrails

- **Preserve source & baseline files:** treat `original/`, `references/`, and the archived `archive/assembly/` backup as read-only. Never overwrite upstream STLs or photos.
- **Respect `.gitignore` exclusions:** keep `references/printrbot_play/`, `references/photos/community_builds/`, and `cad/hardware/sources/mcmaster/` untracked.
- **Large CAD exchange files:** `*.step`, `*.STEP`, `*.stp`, `*.STP` are tracked via **Git LFS** (`.gitattributes`).
- **SolidCraft multi-project safety:** the user works on a separate **`JXY2-300`** SolidCraft project. Prefer headless `solidcraft-cli`, or open files in `new_tab: true` with explicit `document_id`.
- **Save `.sc` files with `file.save` inside scripts**, not `solidcraft-cli run --out foo.sc` (which writes uncompressed 10× larger JSON).
- **Pass `--keep-plugin-approvals`** when running `solidcraft-cli` against `cad/assembly/HyperCube_AsBuilt.sc` (uses `techsquid-extrusions`).
- **Configuration occurrence IDs:** `As_Built` and `Redesigned_Z_Bushing` suppress numeric occurrence IDs (`100` and `116`). Verify target labels after rebuilding if occurrences shift.
- **Known excluded/unchecked interference models:** `cad/hardware/vitamins/ramps14.sc` (`438` bodies / `166` open shells) and pair `Z_Nut_Mount:1 ↔ Z_T8_Brass_Nut:1` stall boolean checks; exclude them rather than moving parts.
- **Never delete old assets or push without user approval**; archive superseded files under `archive/`.

## Common Commands

```powershell
# Inspect & rebuild both configurations on the master assembly
solidcraft-cli run --in cad/assembly/HyperCube_AsBuilt.sc <script.json> --keep-plugin-approvals

# Regenerate Z-bushing carriage or fit-test ring STL
solidcraft-cli run --in cad/retrofits/z_bushing/HyperCube_Z_Carriage_Printed_Bushing.sc `
  --param "carriage_L=45" --param "radial_clr=0.250" `
  --out exports/stl/z_bushing/HyperCube_Z_Carriage_12mm_L45_bore_12.50mm.stl

# Python scripts (Windows uses py -3.13)
py -3.13 -m py_compile scripts/build_as_built_cad.py
```

## Editing Checklist

- When moving or renaming any `.sc` file linked by `cad/assembly/HyperCube_AsBuilt.sc`, update `links[id].path` in `document.json` (all link paths are **relative** to `cad/assembly/`), re-attach any invalidated cable/belt route anchors if re-sourcing, rebuild both configs, and verify zero missing links.
- Keep `manifest/parts.yaml` in sync whenever a part's files, status, licence, parameters, or interface changes.
- Verify all relative Markdown links resolve after restructuring or editing docs.
