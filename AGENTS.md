# AGENTS.md — HyperCube Reforged

Start here when working in this repository. Keep edits scoped, check ground truth before quoting numbers, and keep third-party exclusions intact.

## Start Order & Context Pointers

1. **Parts, licences, parameters, interfaces:** read [`manifest/parts.yaml`](manifest/parts.yaml) before editing, moving, or referencing any part.
2. **As-built assembly status, `APPROX`/`EST` items, overlaps, stale-doc corrections:** read [`cad/assembly/README_APPROX_AND_OPEN.md`](cad/assembly/README_APPROX_AND_OPEN.md).
3. **Human overview, CAD open guide, roadmap:** read [`README.md`](README.md).
4. **Legacy reverse-engineering docs (`docs/`):** consult `docs/BOM.csv`, `docs/parts/*.md`, `docs/data/*.json`, `docs/OpenQuestions.md`, `docs/PlayReferenceAnalysis.md` only for detailed STL measurements and history; `cad/assembly/README_APPROX_AND_OPEN.md` supersedes `docs/Assembly.md` and `docs/Verification.md` where they conflict.
5. **Historical session logs (`archive/agent_context/`):** read only when reconstructing past design decisions or tolerance experiments; treat as archival, never as current state.

## Source-of-Truth Hierarchy

1. Confirmed physical measurements from the user
2. Actual `.sc` / `.step` / `.stl` geometry on disk
3. `manifest/parts.yaml` and `cad/assembly/README_APPROX_AND_OPEN.md`
4. `docs/` measurement data and datasheets
5. Reference photos (`references/photos/my_printer/`)
6. `archive/agent_context/` (historical only)

## Conventions

- **Coordinate system (mm, right-handed):** `[0, 0, 0]` = bottom-front-left outer corner of the **bare 2020 frame** (excluding `3-way-2020` 5 mm wrap); `+X` right, `+Y` rear (Z rods, leadscrew, XY idlers, RAMPS, extruder), `+Z` up.
- **Frame parameters ≠ build volume:** `frame_w = 380 mm`, `frame_d = 343 mm`, `frame_h = 350 mm` are **bare outer 2020 dimensions**. Do not treat them as printable bed/volume dimensions.
- **Tags:** `CAD` (from `.sc`/`.step`), `STL` (measured mesh), `DIM` (user/datasheet/config), `STD` (standard spec), `EST` (estimated, needs physical check), `APPROX` (simplified stand-in solid), `UNKNOWN`.

## Hard Guardrails

- **Preserve source files:** treat `original/` and `references/` as read-only. Never overwrite upstream STLs or photos.
- **Respect `.gitignore` exclusions:** keep `references/printrbot_play/`, `references/photos/community_builds/`, and `cad/hardware/sources/mcmaster/` untracked (license/redistribution limits).
- **Large CAD exchange files:** `*.step`, `*.STEP`, `*.stp`, `*.STP` are tracked via **Git LFS** (`.gitattributes`). Verify `git lfs status` before committing large CAD exports.
- **SolidCraft multi-project safety:** the user works on a separate **`JXY2-300`** SolidCraft project. Prefer headless `solidcraft-cli`, or open files in `new_tab: true` with explicit `document_id`.
- **Save `.sc` files with `file.save` inside scripts**, not `solidcraft-cli run --out foo.sc` (which writes uncompressed 10× larger JSON that can exceed SolidCraft's 256 MB limit).
- **Pass `--keep-plugin-approvals`** when running `solidcraft-cli` against `cad/assembly/HyperCube_AsBuilt.sc` (uses `techsquid-extrusions`).
- **Configuration occurrence IDs:** `As_Built` and `Redesigned_Z_Bushing` suppress numeric occurrence IDs (`100` and `116`). Verify target labels after rebuilding if occurrences are inserted or removed before `Z_Carriage_AsBuilt_Group`.
- **Known excluded/unchecked interference models:** `cad/hardware/vitamins/ramps14.sc` (`438` bodies / `166` open shells) and pair `Z_Nut_Mount:1 ↔ Z_T8_Brass_Nut:1` stall boolean checks; suppress/exclude them during automated interference runs rather than moving parts.
- **Never delete old assets or push without user approval**; archive superseded files under `archive/`.

## Common Commands

```powershell
# Inspect & rebuild both configurations on the master assembly
solidcraft-cli run --in cad/assembly/HyperCube_AsBuilt.sc <script.json> --keep-plugin-approvals

# Verify a STEP export by reopening directly (file.import needs a plugin)
solidcraft-cli eval cad/assembly/HyperCube_AsBuilt.step
solidcraft-cli snapshot cad/assembly/HyperCube_AsBuilt.step --out verify.png

# Regenerate Z-bushing carriage or fit-test ring STL
solidcraft-cli run --in cad/retrofits/z_bushing/HyperCube_Z_Carriage_Printed_Bushing.sc `
  --param "carriage_L=45" --param "radial_clr=0.250" `
  --out exports/stl/z_bushing/HyperCube_Z_Carriage_12mm_L45_bore_12.50mm.stl

# Python scripts (Windows uses py -3.13)
py -3.13 -m py_compile scripts/build_as_built_cad.py
```

## Editing Checklist

- When moving or renaming any `.sc` file linked by `cad/assembly/HyperCube_AsBuilt.sc`, update `links[id].path` in `document.json` (all link paths are **relative** to `cad/assembly/`), rebuild both configs, and verify zero missing links.
- Keep `manifest/parts.yaml` in sync whenever a part's files, status, licence, parameters, or interface changes.
- Verify all relative Markdown links resolve after restructuring or editing docs.
