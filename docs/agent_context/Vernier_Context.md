# Vernier_Context.md — Persistent Engineering Memory (Append-Only)

- **Agent Name:** `Vernier`
- **Role:** Part Documentation & Metrology Spec Agent for **HyperCube Reforged**
- **Created:** `2026-12-31T10:09+05:00`
- **Rule:** **Append-only.** Never delete, rewrite, or reorder prior entries. Record dated updates using **I believed**, **I knew**, and **I now know**, with direct evidence. Corrections go below older entries.

---

## 2026-12-31 10:09 (+05:00) — Initialization

- **I knew:** Project root is `D:\NextCloud\Documents\Jiddat3D\3DPrinting\HyperCubePartsRedesign`. Four earlier agents left archival dumps in `archive/agent_context/` (`Caliper`, `Datum`, `Ledger`, `Vektor`). The repository was restructured onto `main` (`703a173`) with Git LFS tracking `*.step`/`*.STEP`/`*.stp`/`*.STP`.
- **I believed:** `manifest/parts.yaml` lists 58 part entries across `original/tech2c/`, `original/community/`, `cad/as_built/printed_parts/`, `cad/retrofits/z_bushing/`, `cad/hardware/`, and `references/compliant_bushing_mit/`. Most `cad/as_built/printed_parts/*.sc` files are dumb mesh conversions (`0` params) except `Z_Endstop_Holder_APPROX.sc`.
- **I now know:** Starting a fresh, read-only documentation phase as `Vernier`. First action is reading `AGENTS.md`, `manifest/parts.yaml`, and `cad/assembly/README_APPROX_AND_OPEN.md`, then building a geometry-verified inventory of every STL in the repo and its `.sc` counterpart before showing the list to the user and stopping.
- **Evidence:** User brief (`2026-12-31T10:08:56+05:00`). Scope: specs only under `docs/design_specs/` (plus this append-only context log under `docs/agent_context/`); do not design `.sc` parts, edit existing files, commit, or push.

## 2026-12-31 10:10 (+05:00) — Step 1 Inventory Complete (52 STLs, 57 `.sc` Files)

- **I believed:** Matching STLs to `.sc` files by filename alone might miss renamed imports (such as `Bed_Corner_Bracket_M4.sc` and `RepRapDiscount_LCD_mount.sc`), and `manifest/parts.yaml` parameter counts might match `document.json`.
- **I knew:** There are 27 STLs in `original/tech2c/stl/` and 7 STLs in `original/community/`, plus exports and MIT reference STLs. `manifest/parts.yaml` lists `HyperCube_Z_Carriage_Printed_Bushing.sc` (23 non-model params), `HyperCube_Z_Bushing_Fit_Test_Ring.sc` (15 non-model params), and `Z_Endstop_Holder_APPROX.sc` (23 non-model params).
- **I now know:**
  - Repository contains **52 `.stl` files** and **57 `.sc` files** (excluding `references/printrbot_play/play-complete.sc` and `.git/`).
  - **1 exact SHA-256 duplicate STL** (skipped): `archive/duplicates/2020-extrusion-corner-bracket-guides-rotated_M4.stl` == `original/community/2020-extrusion-corner-bracket-guides-rotated_M4.stl` (`2417f186dcc0`).
  - **17 exported STLs from existing parametric `.sc`/`.scad` files** (skipped): `2` in `exports/stl/z_bushing/`, `2` in `exports/stl/fit_test/`, and `13` in `references/compliant_bushing_mit/stl/`.
  - **24 STLs have converted-mesh `.sc` counterparts** (`mesh_import` + `mesh_convert`, `0` params — NOT parametric): `23` in `cad/as_built/printed_parts/` (including renamed `Bed_Corner_Bracket_M4.sc` ← `2020-extrusion-corner-bracket-guides-rotated_M4.stl` [rotated bbox `20.00×20.00×18.00` vs original `25.46×18.00×16.61`], and `RepRapDiscount_LCD_mount.sc` ← `RepRapDiscount_Smart_Controller_mount.stl` [bbox `25.66×79.57×10.00`]) plus `1` unused in `archive/unused_cad/Dual_bushing_holder.sc` ← `Dual_bushing_holder.stl`.
  - **10 STLs have NO `.sc` counterpart at all** (`Bowden_Motor_v1.1.stl` is **non-watertight**, `wt=False`): `Bowden_Motor_v1.1`, `XY_Joiner_v1.1`, `Spool_Axle_Clamp`, `E3D_sensor_mount_v1.2`, `Z_EndStop_v1.2`, `Bowden_Knob`, `Fan_Duct_v1.2`, `Y_EndStop`, `Bowden_Idler`, `Z_EndStop_Adjust_v1.1`.
  - **Most complex STL** by triangle count, volume, and feature density: `original/tech2c/stl/X_Carriage_v1.2.stl` (`20,378` tris, `63.50 × 80.00 × 16.75 mm`, `32,387.6 mm³`, watertight).
  - **Correction note on `cad/hardware/vitamins/lm8uu.sc`:** `document.json` shows `params=0` (4 features: `import:1, sketch:3`), not `8` parametric user parameters — those 8 entries in earlier inspections were internal model params (`model: true`). Similarly `gt2_20t_pulley.sc` has `15` non-model params (`model: false`).
  - **Evidence:** `vernier_inventory.py` (`trimesh` + `zipfile` + SHA-256) and `solidcraft-cli eval` + `mesh_import` `file` field inspection across all 24 converted-mesh `.sc` files. Next: stop and present the Step 1 list to the user before writing Step 2 specs (starting with `X_Carriage_v1.2`).

## 2026-12-31 10:18 (+05:00) — Step 2 Complete: All 34 Part Specs & 68 Images Generated

- **I believed:** `shapely` would be available for polygon nesting, and matplotlib's 3D `Poly3DCollection` with 10k-tri decimation would render clean isometric previews.
- **I knew:** Visual inspection beats blind script output — running `X_Carriage_v1.2` first caught every flaw before batch execution.
- **I now know:**
  - `shapely` is not installed in Python 3.13; switching to `matplotlib.path.Path.contains_point` + pure-numpy 6-fold phasor hex detection detected **40 loops & 6 concentric stacks** on `X_Carriage_v1.2` cleanly.
  - Matplotlib `mplot3d` decimation produced see-through Swiss-cheese previews; replacing it with a **full-triangle, back-face-culled, camera-space depth-sorted painter's renderer** (with two-point studio lighting and RGB axis triads) produced crisp, solid, CAD-grade dual-angle isometric views for all 34 parts in `22.9 s` (`errors=0`).
  - Visual cross-checks against generated drawings and real photos (`X_carriage.jpg`, `9.29.24 PM.jpeg`, `9.29.15 PM (1).jpeg`) confirmed:
    - `EndStopNano_8mm.stl` is the `8 mm` twin of `original/community/enstopmicroswitch12mm.scad` (already modeled parametrically as `Z_Endstop_Holder_APPROX.sc` for `12 mm`), explaining `0` closed loops (open C-jaw snap clip).
    - `2020-extrusion-corner-bracket-guides-rotated_M4.stl` is tilted **45° in XZ** (`Z = 41.45..58.06 mm`), producing elliptical orthogonal slices; `cad/as_built/printed_parts/Bed_Corner_Bracket_M4.sc` is the de-rotated version (`20.00 × 20.00 × 18.00 mm`).
    - `Bowden_Motor_v1.1.stl` is the **only non-watertight STL** (`4` non-manifold edges, internal printed coupler threads).
    - `RAMPS_mount.stl` has `2× M3` counterbored rail holes (not M5), zip-tie cutouts, and `45°` support chamfers visible in `9.29.15 PM (1).jpeg`.
    - Pre-existing typo noticed in legacy `docs/parts/*.md` (untouched per read-only rule): stale `references/photos/original/tech2c/stl/...` photo paths.
    - URL-encoding `(`/` )` as `%28`/`%29` in WhatsApp photo filenames resolved all 14 Markdown parser breaks (`174/174 OK, 0 broken`).
  - **Deliverables created (no existing files edited, nothing committed/pushed):**
    - `docs/design_specs/` — `34` part spec `.md` files + `docs/design_specs/README.md` (`35` `.md` total)
    - `docs/design_specs/images/` — `68` PNGs (`34` dimensioned 4-view + Section A–A drawings, `34` dual-angle shaded isometric renders)
    - `docs/agent_context/Vernier_Context.md` (this append-only log)
  - **Evidence:** `git status --short` shows only `?? docs/agent_context/` and `?? docs/design_specs/`. All 174 links verified resolving `OK`.
