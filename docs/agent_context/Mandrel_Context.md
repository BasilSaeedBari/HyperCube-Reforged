# Mandrel_Context.md — Persistent Engineering Memory (Append-Only)

- **Agent Name:** `Mandrel`
- **Role:** SolidCraft Parametric CAD Rebuild Specialist for **HyperCube Reforged**
- **Created:** `2026-12-31T10:25+05:00`
- **Rule:** **Append-only.** Never delete, rewrite, or reorder prior entries. Every dated entry records **I believed**, **I knew**, and **I now know**, backed by direct evidence. Corrections go below older entries.

---

## 2026-12-31 10:25 (+05:00) — Initialization & Start-Order Audit

- **I believed:** SolidCraft CLI was at `0.76.0` (from earlier agent notes) and all 34 parts in `docs/design_specs/README.md` would be rebuilt one-by-one into `cad/as_built/printed_parts/` or a new folder for Priority 2 STLs.
- **I knew:**
  - Repository root is `D:\NextCloud\Documents\Jiddat3D\3DPrinting\HyperCubePartsRedesign`.
  - Earlier agent names (`Caliper`, `Datum`, `Ledger`, `Vektor`, `Vernier`) must not be reused; chosen permanent name is **`Mandrel`**.
  - Three parts are already native parametric `.sc` and are skipped: `cad/retrofits/z_bushing/HyperCube_Z_Carriage_Printed_Bushing.sc` (`23` params), `cad/retrofits/z_bushing/HyperCube_Z_Bushing_Fit_Test_Ring.sc` (`15` params), and `cad/as_built/printed_parts/Z_Endstop_Holder_APPROX.sc` (`23` params).
  - Source-of-truth hierarchy: user physical measurements → actual `.sc`/`.step`/`.stl` geometry on disk → `manifest/parts.yaml` & `cad/assembly/README_APPROX_AND_OPEN.md` → `docs/` → photos → `archive/agent_context/`.
  - `original/` and `references/` are strictly read-only; never delete old assets (archive replaced mesh-converted `.sc` files under `archive/converted_meshes/` unless user prefers a staging folder); never push without approval; respect `.gitignore` exclusions and Git LFS for `*.step`.
  - Master assembly `cad/assembly/HyperCube_AsBuilt.sc` uses `techsquid-extrusions` (always pass `--keep-plugin-approvals`), stores relative `links[id].path`, and suppresses occurrence IDs `100` (`Z_Carriage_AsBuilt_Group:1`) and `116` (`Z_Carriage_Redesign_Group:1`) across `As_Built` and `Redesigned_Z_Bushing`.
  - `frame_w = 380 mm`, `frame_d = 343 mm`, `frame_h = 350 mm` are bare outer 2020 frame dimensions, never build volume.
- **I now know:**
  - `solidcraft-cli` is upgraded to **`0.78.0`** (includes `solidcraft-modeling`, `solidcraft-checking`, `solidcraft-editing`, `solidcraft-mechanisms`, `solidcraft-conjure`, `solidcraft-sheetmetal`, `solidcraft-reporting`).
  - Read `AGENTS.md`, `manifest/parts.yaml` (`1413` lines, all 58 entries), `cad/assembly/README_APPROX_AND_OPEN.md` (`124` lines), `docs/design_specs/README.md` (`34` parts indexed: `#1–#23` active/legacy converted-mesh `.sc`, `#24` archived `Dual_bushing_holder`, `#25–#34` mesh-only STLs), `solidcraft-modeling` (`SKILL.md` + `reference.md`), and `solidcraft-checking` (`SKILL.md`).
  - Existing `cad/` subfolders are `assembly/`, `as_built/`, `hardware/`, `retrofits/`; `archive/` subfolders are `agent_context/`, `duplicates/`, `legacy_build123d/`, `legacy_docs/`, `unused_cad/` (no `archive/converted_meshes/` yet).
  - Four duplicate part families are candidates for unification (pending user approval):
    1. `XY_Joiner_8mm_v1.1` (`#3`) + `XY_Joiner_v1.1` (`#26`) → `XY_Joiner.sc` (`x_rod_d = 8 / 10 mm`; also pending user decision on `1.00 mm` belt-plane gap vs `XY_Idler` and `0.707 mm³` `F623ZZ` flange graze).
    2. `XY_Motor_left` (`#8`) + `XY_Motor_right` (`#9`) → `XY_Motor_Mount.sc` (`hand`, `belt_plane_offset` — non-mirror).
    3. `Y_Shaft_Clamp` (`#13`) + `Y_Shaft_Clamp_Left_Motor` (`#12`) → `Y_Shaft_Clamp.sc` (independent left/right ear lengths).
    4. `EndStopNano_8mm` (`#19`) + `Z_Endstop_Holder_APPROX.sc` → `Rod_Endstop_Holder.sc` (`rod_d = 8 / 10 / 12 mm`).
  - Ready to present the confirmed name, rebuild order, proposed simple sanity-check starting part (`X_Carriage_beltclamp`), and open choices to the user and pause for OK before modeling any part.
- **Evidence:** Direct reads of `manifest/parts.yaml`, `cad/assembly/README_APPROX_AND_OPEN.md`, `docs/design_specs/README.md`, `docs/agent_context/Vernier_Context.md`; `solidcraft-cli --version` → `0.78.0`; `solidcraft-cli skill solidcraft-modeling` & `solidcraft-checking`; directory listing of `cad/`, `archive/`, `docs/agent_context/`.

## 2026-12-31 10:33 (+05:00) — User Choices Approved & Part 1 (`X_Carriage_beltclamp`, `XY-010`) Complete

- **I believed:** Based on §7 prose in `docs/design_specs/X_Carriage_beltclamp.md` ("Rounded-end bar"), `X_Carriage_beltclamp` had rounded ends and plain cylindrical holes; and `trimesh.proximity.closest_point` would run out-of-the-box without `rtree`; and `component.update_links {"all": true}` would cleanly refresh only changed parts.
- **I knew:**
  - User approved all 4 open choices (`2026-12-31T10:26+05:00`):
    1. Start with `X_Carriage_beltclamp` (sanity check), then Priority 1 (`#1–#23`) ascending complexity → Priority 2 (`#24–#34`).
    2. Archive replaced converted-mesh `.sc` files to `archive/converted_meshes/` and place parametric replacements in-place in `cad/as_built/printed_parts/`; save Priority 2 (`#24–#34`) in `cad/optional/`.
    3. Unify all 4 duplicate families (`XY_Joiner.sc`, `XY_Motor_Mount.sc`, `Y_Shaft_Clamp.sc`, `Rod_Endstop_Holder.sc`) using SolidCraft configurations/parameters.
    4. In `XY_Joiner`, expose `belt_gap_mm` and `flange_clr_mm`, defaulting to as-built STL geometry (`13.0 mm`) for `≤ 0.10 mm` match, plus a `Reforged` configuration (`14.0 mm` belt gap, zero `F623ZZ` flange graze).
  - Source STL `original/tech2c/stl/X_Carriage_beltclamp.stl` has `2,336` tris, bbox `[-3.00, -16.00, 0.00]..[3.00, 16.00, 2.50]` (`6.00 × 32.00 × 2.50 mm`), volume `413.7482 mm³`, watertight.
- **I now know:**
  - **Spec correction (`docs/design_specs/X_Carriage_beltclamp.md` §7):** The part is a **sharp-cornered rectangular bar** (NOT rounded ends), with a **`0.50 mm × 45°` bottom perimeter chamfer** (`Z = 0.0..0.5 mm`, bottom face `5.00 × 31.00 mm`) AND **`0.50 mm × 45°` bottom chamfers on all 3 M3 holes** (flaring `Ø3.00 → Ø4.00 mm` at `Z = 0.0 mm`, which explains why §5.1 orthogonal slicing saw cylindrical depth `0.37..2.50 mm`). Verified directly against STL vertices at `Z = 0.0, 0.5, 2.5 mm`, Section A–A drawing, and `references/photos/tech2c_original/X_carriage.jpg`.
  - **Metrology toolchain note:** `rtree` is not installed in Python 3.13, so built a reusable pure `numpy` + `scipy.spatial.cKDTree` + `trimesh.triangles.closest_point` verifier (`scratch/verify_part_vs_stl.py`) that computes exact bidirectional point-to-triangle surface deviation without `rtree` or `shapely`.
  - **SolidCraft 0.78.0 link-update rule:** Calling `component.update_links {"all": true}` on `HyperCube_AsBuilt.sc` re-ingests unrelated 0.76-era links (`Z_Endstop_Holder_APPROX`, `RAMPS_14_Mega`) and causes `config.rebuild_all` `failed=2` due to `Cable_Z_Endstop` anchor verification; calling targeted `component.update_links {"components": ["<CompName>"]}` updates ONLY the replaced part cleanly with `config.rebuild_all` `failed=0`.
  - **Part 1 (`XY-010`, `cad/as_built/printed_parts/X_Carriage_beltclamp.sc`) Acceptance Results — ALL PASS:**
    - Archived converted mesh: `archive/converted_meshes/X_Carriage_beltclamp.sc` (`260 KB`, `938` faceted faces).
    - New native parametric `.sc`: `9` parameters (`bar_w=6.00`, `hole_pitch=13.25`, `end_margin=2.75`, `bar_t=2.50`, `hole_d=3.00`, `bottom_chamfer=0.50`, `hole_chamfer=0.50`, derived `bar_l=2*(hole_pitch+end_margin)=32.00`, `straight_h=bar_t-bottom_chamfer=2.00`), `2` constrained sketches (`dof=0`), `4` parametric extrudes (tapered `±45°` chamfers — zero fragile edge picks), `16` analytical faces (`10` planes, `3` cylinders, `3` cones), `closed=True`, `0` non-manifold edges, `0` timeline errors/warnings.
    - BBox error: **`0.0000 mm`** per axis (`[-3.00, -16.00, 0.00]..[3.00, 16.00, 2.50]`, target `±0.05 mm`).
    - Volume: `413.7253 mm³` B-rep / `413.7465 mm³` finest STL vs `413.7482 mm³` source STL (**`-0.0004%`**, target `±1.0%`).
    - Holes (`inspect.holes`): `(0.0000, -13.2500)`, `(0.0000, 0.0000)`, `(0.0000, +13.2500)` all **`Ø3.0000 mm`** thru + `Ø4.0000 mm` bottom chamfer (target `±0.05 mm`).
    - Surface deviation vs. STL: **`0.054 mm`** max bidirectional (`0.00086 mm` src→rebuilt, `0.00024 mm` 95th pct, `0.00013 mm` mean; target `≤ 0.10 mm`).
    - Parametric flex tests: `(bar_w=8, hole_pitch=16)` → `8.00×37.50×2.50 mm`, `closed=True, errs=0`; `(bar_t=4, hole_d=3.4)` → `6.00×32.00×4.00 mm`, `closed=True, errs=0`.
    - Master assembly `HyperCube_AsBuilt.sc`: `component.links` `49` total / `0` missing; targeted `component.update_links ["X_BeltClamp"]` + `config.rebuild_all` `failed=0`, occ `100` (`Z_Carriage_AsBuilt_Group:1`) & occ `116` (`Z_Carriage_Redesign_Group:1`) intact; `X_Carriage_beltclamp` in assembly verified `16` faces, `bbox=[212..218]×[172.5..175.0]×[266..298]`.
    - Updated `manifest/parts.yaml` (`XY-010` → `parametric_sc`).
- **Evidence:** `scratch/p01_build_res.json`, `verify_part_vs_stl.py` exit `0`, `p01_iso.png` & `p01_bottom.png` visual inspection, `scratch/chk_asm_p01_one_res.json`, `manifest/parts.yaml`.

## 2026-12-31 11:18 (+05:00) — Folder Separation (`cad/parametric/`) & Part 2 (`Z_Carriage_clamp_v1.1`, `Z-002`) Complete

- **I believed:** Replaced Priority 1 parts would overwrite `cad/as_built/printed_parts/` in-place with originals moved to `archive/converted_meshes/`.
- **I knew:** User asked (`2026-12-31T11:14+05:00`) to keep all newly designed native parametric `.sc` files in a **separate folder** from outside/upstream converted-mesh parts (`cad/as_built/printed_parts/`).
- **I now know:**
  - Established dedicated folder **`cad/parametric/`** for newly designed native parametric `.sc` Priority 1 parts and **`cad/parametric/optional/`** for Priority 2 (`#24–#34`).
  - Moved our native parametric `X_Carriage_beltclamp.sc` to `cad/parametric/X_Carriage_beltclamp.sc`, restored the upstream converted-mesh `X_Carriage_beltclamp.sc` back into `cad/as_built/printed_parts/X_Carriage_beltclamp.sc`, and updated `manifest/parts.yaml` (`cad_sc: cad/parametric/...`, `converted_mesh_sc: cad/as_built/printed_parts/...`).
  - **Part 2 (`Z-002`, `cad/parametric/Z_Carriage_clamp_v1.1.sc`) Acceptance Results — ALL PASS:**
    - Geometry verified directly against `original/tech2c/stl/Z_Carriage_clamp_v1.1.stl`, 4-view/Section A–A drawing, and `9.29.17 PM (1).jpeg`: exact `R_in = 10.50 mm` (`Ø21.00 mm`) inner saddle, `R_out = 13.50 mm` outer crown with exact tangent wings to `(±16.00, 8.00)`, `2×` trapezoidal side screw-head pockets (`Y = 5.00 mm` floor, `X = ±10.00 mm` vertical flat `Z = 4.50..7.50 mm`, `36.87°` sloped walls to `Z = 0/12` at `X = ±16.00`), and `2× Ø3.30 mm` M3 clearance holes at `(±13.00, Z = 6.00)`.
    - New native parametric `.sc`: `17` parameters (`10` user + `7` exact derived tangent/radius expressions), `3` fully constrained sketches (`dof = 0` on all 3), `3` extrudes (zero fragile edge picks), `20` analytical faces (`16` planes, `4` cylinders), `closed = True`, `0` non-manifold edges, `0` timeline errors/warnings.
    - BBox error: **`0.0000 mm`** per axis (`[-16.00, 0.00, 0.00]..[16.00, 13.50, 12.00]`, target `±0.05 mm`).
    - Volume: `1770.7100 mm³` B-rep / `1770.7977 mm³` STL vs `1769.9514 mm³` source STL (**`+0.0478%`**, target `±1.0%`).
    - Holes (`inspect.holes`): `(-13.0000, 5.0000, 6.0000)` & `(13.0000, 5.0000, 6.0000)`, both `Ø3.3000 mm`, depth `5.0000 mm` (target `±0.05 mm`).
    - Surface deviation vs. STL: **`0.0728 mm` max bidirectional** (`0.0101 mm` src→rebuilt, `0.00742 mm` 95th pct, `0.00152 mm` mean; target `≤ 0.10 mm`).
    - Parametric flex tests: `(bearing_od=19, bolt_pitch=24)` → `30.00×12.50×12.00 mm`, `closed=True, errs=0`; `(clamp_h=15, wall_t=4)` → `32.00×14.50×15.00 mm`, `closed=True, errs=0`.
    - Read-only master assembly drop-in relink test (`HyperCube_AsBuilt.sc`, `component.relink Z_Carriage_Clamp → cad/parametric/Z_Carriage_clamp_v1.1.sc`): `config.rebuild_all` `failed=0`, `missing_links=0`, occ `100` (`Z_Carriage_AsBuilt_Group:1`) & `116` (`Z_Carriage_Redesign_Group:1`) intact, `20` faces in assembly, exact world bbox `[77.00..90.50]×[283.25..315.25]×[193.75..205.75]`.
    - Updated `manifest/parts.yaml` (`Z-002` → `parametric_sc`).
- **Evidence:** `scratch/p02_build_res.json`, `verify_part_vs_stl.py` exit `0`, `p02_iso1.png` & `p02_iso2.png` visual comparison, `scratch/relink_p02_res.json`, `manifest/parts.yaml`.

## 2026-12-31 11:24 (+05:00) — Part 3 (`Bed_Support_v1.1`, `BED-001`) Complete & Verifier Exact Refinement

- **I believed:** `verify_part_vs_stl.py`'s `k_tri=24` KD-tree candidate lookup was sufficient for max surface deviation, and `clockwise: true` would cut inward arcs on `XZ` plane.
- **I knew:** Source STL `original/tech2c/stl/Bed_Support_v1.1.stl` is an S/Z-shaped bracket (`40.00 × 25.00 × 10.00 mm`, `2513.9187 mm³`) with `R = 3.00 mm` outer XY bend at `(0,0)`, `R = 3.00 mm` top/bottom XZ end fillets at `X = -15` and `X = +25`, a `5.50 mm` U-slot (`X = 12.25..17.75, Z = 2.50..10.00`), `Ø5.30 mm` M5 rail hole along X at `(Y=15, Z=5)`, and `Ø3.30 mm` M3 leveling hole along Y at `(X=-11.5, Z=5)`.
- **I now know:**
  - On `XZ` (`x=+X, y=-Z`), quarter-circle corner fillet cuts require `clockwise: false`; flipping all 4 end-fillet arcs resolved the initial build failure immediately.
  - Large planar triangles in STLs can cause a pure `k_tri=24` surface-sample KD-tree to miss the owning flat triangle on outlier points (falsely reporting `0.123 mm` on a flat face!). Adding vectorized AABB-filtered exact all-triangle refinement in `scratch/verify_part_vs_stl.py` for any point `> 0.015 mm` eliminates false KD-tree overestimates completely.
  - **Part 3 (`BED-001`, `cad/parametric/Bed_Support_v1.1.sc`) Acceptance Results — ALL PASS:**
    - New native parametric `.sc`: `16` parameters, `5` fully constrained sketches (`dof = 0` on all 5), `5` extrudes (zero fragile edge picks), `21` analytical faces, `closed = True`, `0` non-manifold edges, `0` timeline errors/warnings.
    - BBox error: **`0.0000 mm`** per axis (`[-15.00, 0.00, 0.00]..[25.00, 25.00, 10.00]`, target `±0.05 mm`).
    - Volume: `2513.9413 mm³` B-rep / `2513.9419 mm³` STL vs `2513.9187 mm³` source STL (**`+0.0009%`**, target `±1.0%`).
    - Holes (`inspect.holes`): M3 `(-11.5000, 25.0000, 5.0000)` `Ø3.3000 mm` depth `4.5000 mm`; M5 `(5.0000, 15.0000, 5.0000)` `Ø5.3000 mm` depth `5.0000 mm` (target `±0.05 mm`).
    - Surface deviation vs. STL: **`0.0160 mm` max bidirectional** (`0.00089 mm` src→rebuilt, `0.00045 mm` 95th pct, `0.00009 mm` mean; target `≤ 0.10 mm`).
    - Parametric flex tests: `(bed_arm_len=18, part_h=12)` → `43.00×25.00×12.00 mm`, `closed=True, errs=0`; `(slot_w=6.5, m3_hole_d=4.2)` → `40.00×25.00×10.00 mm`, `closed=True, errs=0`.
    - Read-only master assembly drop-in relink test (`HyperCube_AsBuilt.sc`, `component.relink Bed_Support → cad/parametric/Bed_Support_v1.1.sc`): `config.rebuild_all` `failed=0`, `missing_links=0`, occ `100` & `116` intact, `21` faces in assembly.
    - Updated `manifest/parts.yaml` (`BED-001` → `parametric_sc`).
- **Evidence:** `scratch/p03_build_res.json`, `verify_part_vs_stl.py` exit `0`, `p03_iso1.png` & `p03_iso2.png` visual inspection, `scratch/relink_p03_res.json`, `manifest/parts.yaml`.

## 2026-12-31 11:28 (+05:00) — Part 4 (`Bed_Corner_Bracket_M4`, `FRM-BRK-BED`) Complete

- **I believed:** The M4 hole offset from the inner corner and guide-rib width on `Bed_Corner_Bracket_M4` were open questions (`~5.8 mm` guide tab, `~4.3 mm` bolt hole estimated in §7 of `2020-extrusion-corner-bracket-guides-rotated_M4.md`).
- **I knew:** Raw STL `original/community/2020-extrusion-corner-bracket-guides-rotated_M4.stl` (`402` tris, `2760.5718 mm³`) is tilted `45°` in XZ, while `cad/as_built/printed_parts/Bed_Corner_Bracket_M4.sc` is its de-rotated upright counterpart (`[-2.00, -2.00, -9.00]..[18.00, 18.00, 9.00]`).
- **I now know:**
  - **Exact de-rotated measurements (settling §8 open question):** Leg length `18.00 mm`, width `18.00 mm` (`Z = -9..+9`), flange thickness `4.00 mm`, side gusset walls `3.00 mm` (`12.00 mm` central recess), 45° diagonal `X + Y = 20.50 mm` (`end_flat = 2.50 mm`), T-slot guide rib width **`4.70 mm`** (`Z = -2.35..+2.35`, depth `1.00 mm`, corner nose `-2.00 mm`, tip bevel `(17.00,-1.00)→(18.00,0.50)`), and **both M4 clearance holes are `Ø4.40 mm` centered at `12.50 mm` from the inner corner** (raw STL had one hole slightly off-center at `Z = +0.052 mm`; centered cleanly at `Z = 0.00 mm` in the parametric model).
  - **Part 4 (`FRM-BRK-BED`, `cad/parametric/Bed_Corner_Bracket_M4.sc`) Acceptance Results — ALL PASS:**
    - New native parametric `.sc`: `14` parameters (`12` user + `2` derived), `5` fully constrained sketches (`dof = 0` on all 5), `5` extrudes (zero edge picks), `24` analytical faces, `closed = True`, `0` non-manifold edges, `0` timeline errors/warnings.
    - BBox error vs. de-rotated `.sc`: **`0.0030 mm`** max axis (`[-2.00, -2.00, -9.00]..[18.00, 18.00, 9.00]`, target `±0.05 mm`).
    - Volume: `2761.2802 mm³` B-rep / `2761.3201 mm³` STL vs `2760.5718 mm³` ref (**`+0.0271%`**, target `±1.0%`).
    - Holes (`inspect.holes`): `(4.0000, 12.5000, 0.0000)` & `(12.5000, 4.0000, 0.0000)`, both **`Ø4.4000 mm`**, depth `5.0000 mm` (target `±0.05 mm`).
    - Surface deviation vs. de-rotated STL: **`0.0582 mm` max bidirectional** (`0.00449 mm` 95th pct, `0.00231 mm` mean; max reflects the `0.052 mm` Z-centering symmetry cleanup; target `≤ 0.10 mm`).
    - Parametric flex tests: `(leg_len=24, bolt_d=5.3)` → `26.00×26.00×18.00 mm`, `closed=True, errs=0`; `(bracket_w=20, guide_w=5.5)` → `20.00×20.00×20.00 mm`, `closed=True, errs=0`.
    - Read-only master assembly drop-in relink test (`HyperCube_AsBuilt.sc`, `component.relink Bed_Corner_Brk → cad/parametric/Bed_Corner_Bracket_M4.sc`): `config.rebuild_all` `failed=0`, `missing_links=0`, occ `100` & `116` intact, `24` faces in assembly.
    - Updated `manifest/parts.yaml` (`FRM-BRK-BED` → `parametric_sc`).
- **Evidence:** `scratch/p04_build_res.json`, `verify_part_vs_stl.py` exit `0`, `p04_iso1.png` & `p04_iso2.png` visual comparison against `2020-extrusion-corner-bracket-guides-rotated_M4_iso.png` & `9.29.16 PM (2).jpeg`, `scratch/relink_p04_res.json`, `manifest/parts.yaml`.


## 2026-12-31 11:37 (+05:00) — Part 5 (`Z_Shaft_Clamp_v1.2`, `Z-006`) Complete

- **I believed:** `Z_Shaft_Clamp_v1.2`'s `0.50 mm × 45°` bottom chamfer on the complex concave L-slit + `-X` pocket + rod bore profile might require fragile edge selections or separate chamfer solids.
- **I knew:** Source STL `original/tech2c/stl/Z_Shaft_Clamp_v1.2.stl` (`3,638` tris, `5,811.9548 mm³`, `[-9.25, -42.50, 0.00]..[9.25, 10.50, 25.00]`, watertight) holds the `12 mm` Z smooth rod at `rod_offset_y = 23.75 mm` from the rear 2020 rail inner face (`Y = -22.50 mm`), with an M5 rail bolt at `(0, -32.50)`, vertical rail tab (`Y = -22.50..-17.50`, `Z = 5..25`, `R = 5.00` top corners, `10.00 × 6.50 mm` rectangular window centered at `Z = 15.00`), `2.50 mm × 45°` gusset ramp (`Y = -17.50..-15.00`, `Z = 7.00..9.50`), L-shaped pinch slit (`1.00 mm` cross-slit + `1.75 mm` vertical slit at `X = 2.50..4.25`), `-X` M3 head pocket (`1.50 × 7.00 mm`), and `Ø3.30 mm` M3 pinch bolt at `(Y = -10.50, Z = 3.50)`.
- **I now know:**
  - Extruding the single continuous concave `Base_Profile` (outer loop + `-X` pocket + L-slit + `340°` rod bore arc) downward by `bottom_chamfer = 0.50 mm` with `taper: "-45 deg"` reproduces the exact uniform `0.50 mm × 45°` bottom chamfer across every outer wall, slit wall, pocket wall, and bore entrance simultaneously with zero fragile edge picks!
  - **Part 5 (`Z-006`, `cad/parametric/Z_Shaft_Clamp_v1.2.sc`) Acceptance Results — ALL PASS:**
    - New native parametric `.sc`: `35` parameters (`20` user + `15` exact derived expressions), `7` fully constrained sketches (`dof = 0` on all 7), `49` analytical faces (`35` planes, `9` cylinders, `5` cones), `closed = True`, `0` non-manifold edges, `0` timeline errors/warnings.
    - BBox error: **`0.0000 mm`** per axis (`[-9.25, -42.50, 0.00]..[9.25, 10.50, 25.00]`, target `±0.05 mm`).
    - Volume: `5812.0680 mm³` B-rep / `5812.1041 mm³` finest STL vs `5811.9548 mm³` source STL (**`+0.0026%`**, target `±1.0%`).
    - Holes (`inspect.holes`): M5 `(0.00, -32.50, 0.00)` `Ø5.3000 mm` thru + `90° Ø6.3000 mm` bottom countersink; Z rod bore `(0.00, 1.25, 7.00)` `Ø12.3000 mm` thru; M3 pinch hole `(Y=-10.5000, Z=3.5000)` `Ø3.3000 mm` (`depth 10.25 + 5.00 mm` across slit) (target `±0.05 mm`).
    - Surface deviation vs. STL: **`0.0429 mm` max bidirectional** (`0.00297 mm` src→rebuilt, `0.00171 mm` 95th pct, `0.00036 mm` mean; target `≤ 0.10 mm`).
    - Parametric flex tests: `(z_rod_d=10.30, rod_offset_y=26.00)` → `18.50×55.25×25.00 mm`, `closed=True, errs=0, all dof=0`; `(rail_w=25, clamp_h=9, body_w=22)` → `22.00×59.75×30.00 mm`, `closed=True, errs=0, all dof=0`.
    - Read-only master assembly drop-in relink test (`HyperCube_AsBuilt.sc`, `component.relink Z_Shaft_Clamp → cad/parametric/Z_Shaft_Clamp_v1.2.sc`): `joint_conflicts=[]`, `moved_occurrences=[]`, `config.rebuild_all` `failed=0`, `49` links / `0` missing, occ `100` & `116` intact.
    - Updated `manifest/parts.yaml` (`Z-006` → `parametric_sc`).
- **Evidence:** `scratch/build_p05_Z_Shaft_Clamp.json`, `verify_part_vs_stl.py` exit `0`, `p05_iso1.png` & `p05_iso2.png` visual comparison against `Z_Shaft_Clamp_v1.2_iso.png` & `9.29.17 PM (2).jpeg`, `scratch/p05_holes_rep.json`, `scratch/p05_relink_rep.json`, `manifest/parts.yaml`.


## 2026-12-31 11:41 (+05:00) — Part 6 (`3-way-2020`, `FRM-BRK-OUT`) Complete

- **I believed:** Based on §7 prose in `docs/design_specs/3-way-2020.md`, the 6 M5 rail holes were `Ø5.3 mm` and the horizontal guide ribs started past the Z-post (`X/Y = 25 mm`).
- **I knew:** Source STL `original/community/3-way-2020.stl` (`1,000` tris, `43,180.0358 mm³`, `[0, 0, -5]..[55, 55, 50]`, watertight) wraps all 8 outer bare 2020 corners with `5.00 mm` walls (`bare corner = (5, 5, 0)`), `45°` corner relief cuts, and `6.00 mm` T-slot guide ribs.
- **I now know:**
  - **Spec corrections (`docs/design_specs/3-way-2020.md` §7):**
    1. All `6×` M5 mounting holes are exact **`Ø5.5000 mm`** (not `Ø5.3 mm`), and the baseplate Z-post end-bore hole at `(15, 15)` is exact **`Ø6.5000 mm`**.
    2. All `4×` T-slot alignment ribs are `6.00 mm` wide × `5.00 mm` deep, stopping `3.50 mm` short of the far M5 hole (`Z = 34.50 mm` vertically, `X/Y = 39.50 mm` horizontally), and the two horizontal ribs start at `X/Y = 20.00 mm` (`wall_t + ext_size - rib_h`) so they also engage the bottom `5.00 mm` of the vertical Z-post's `+X` and `+Y` T-slots!
  - **Part 6 (`FRM-BRK-OUT`, `cad/parametric/3-way-2020.sc`) Acceptance Results — ALL PASS:**
    - New native parametric `.sc`: `18` parameters (`9` user + `9` derived), `9` fully constrained sketches (`dof = 0` on all 9), `43` analytical faces, `closed = True`, `0` non-manifold edges, `0` timeline errors/warnings.
    - BBox error: **`0.0000 mm`** per axis (`[0, 0, -5]..[55, 55, 50]`, target `±0.05 mm`).
    - Volume: `43,173.84 mm³` B-rep / `43,174.01 mm³` finest STL vs `43,180.04 mm³` source STL (**`-0.014%`**, target `±1.0%`; delta is purely the 30-gon polygonal hole faceting in the 1,000-tri STL).
    - Holes (`inspect.holes`): all `7` holes exact to `0.0000 mm` — `6× Ø5.5000 mm` at `(5,15,38)`, `(5,43,10)`, `(15,5,38)`, `(43,5,10)`, `(15,43,0)`, `(43,15,0)` and `1× Ø6.5000 mm` at `(15,15,0)` (target `±0.05 mm`).
    - Surface deviation vs. STL: **`0.0525 mm` max bidirectional** (`0.0150 mm` src→rebuilt, `0.0000 mm` 95th pct, `0.00036 mm` mean; target `≤ 0.10 mm`).
    - Parametric flex tests: `(ext_size=30, arm_len=65, m5_hole_d=6.4)` (3030 frame!) → `70×70×70 mm`, `closed=True, errs=0, all dof=0`; `(wall_t=6, rib_w=5.5, rib_h=4)` → `56×56×56 mm`, `closed=True, errs=0, all dof=0`.
    - Read-only master assembly drop-in relink test (`HyperCube_AsBuilt.sc`, `component.relink Corner_3Way_2020 → cad/parametric/3-way-2020.sc`): `joint_conflicts=[]`, `moved_occurrences=[]`, `config.rebuild_all` `failed=0`, `49` links / `0` missing, occ `100` & `116` intact.
    - Updated `manifest/parts.yaml` (`FRM-BRK-OUT` → `parametric_sc`).
- **Evidence:** `scratch/build_p06_3way2020.json`, `verify_part_vs_stl.py` exit `0`, `p06_iso1.png` & `p06_iso2.png` visual comparison against `3-way-2020_iso.png` & `9.29.16 PM.jpeg`, `scratch/p06_build_rep.json`, `scratch/p06_relink_rep.json`, `manifest/parts.yaml`.


## 2026-12-31 11:48 (+05:00) — Part 7 / Unified Family #1 (`Rod_Endstop_Holder.sc` — `EndStopNano_8mm` + `Z_Endstop_Holder_APPROX`) Complete

- **I believed:** `EndStopNano_8mm.stl` matched `enstopmicroswitch12mm.scad` directly at `rod_d = 8 mm` with `clip_open_ratio = 0.90` and `rod_to_switch_wall = 0.50 mm`.
- **I knew:** Source STL `original/community/EndStopNano_8mm.stl` (`2,160` tris, `2,414.9542 mm³`, `[-9.00, -3.50, -7.00]..[9.00, 14.00, 7.00]`, watertight) is an open C-jaw clip for `8 mm` smooth rods holding a `12.8 × 5.8 × 6.5 mm` subminiature microswitch; `original/community/enstopmicroswitch12mm.scad` reconstructs the same family at `10 mm` / `12 mm`.
- **I now know:**
  - **Exact STL vs. OpenSCAD findings (logged for spec accuracy):**
    1. In `EndStopNano_8mm.stl`, the original author kept the exact `10 mm` outer box (`Y_pocket_front = 5.55 mm`, `Y_back = 14.00 mm`) while shrinking the bore to `Ø8.10 mm` (`R = 4.05 mm`), giving **`rod_to_switch_wall = 1.50 mm`** (vs `0.50 mm` on `10/12 mm`) and **`clip_open = 6.668 mm`** (`clip_open_ratio = 0.8335`, vs `0.90` on `10/12 mm`).
    2. The lower wire cavity bottom front wall sits at `Y = y_pocket_front + 1.00 = 6.55 mm` (not `+2.00 mm` as in `enstopmicroswitch12mm.scad`'s typo), with exact `R = 1.00 mm` transitions in `YZ`, `XZ`, and `XY` between `Z = -5.00` and `Z = -4.00`.
    3. SolidCraft `config.column {"param": "<name>"}` creates `"param:<name>"` columns for `config.row`, enabling a true multi-size single-file family (`EndStopNano_8mm`, `EndStopNano_10mm`, `Z_Endstop_12mm`) with `0` rebuild failures across all 3 rows!
  - **Part 7 (`XY-008-ALT` + `Z-007-APPROX` unified, `cad/parametric/Rod_Endstop_Holder.sc`) Acceptance Results — ALL PASS:**
    - New native parametric `.sc`: `48` parameters (`22` user + `26` derived), `3` configurations (`EndStopNano_8mm` active default, `EndStopNano_10mm`, `Z_Endstop_12mm`, `config.rebuild_all` `failed=0`), `8` fully constrained sketches (`dof = 0` on all 8), `50` analytical faces, `closed = True`, `0` non-manifold edges, `0` timeline errors/warnings.
    - BBox error vs. `EndStopNano_8mm.stl`: **`0.00066 mm`** max axis (`[-9.00, -3.50, -7.00]..[9.00, 14.00, 7.00]`, target `±0.05 mm`).
    - Volume: `2,414.78 mm³` B-rep / `2,414.80 mm³` finest STL vs `2,414.95 mm³` source STL (**`-0.0063%`**, target `±1.0%`).
    - Surface deviation vs. `EndStopNano_8mm.stl`: **`0.0247 mm` max bidirectional** (`0.00977 mm` src→rebuilt, `0.00066 mm` 95th pct, `0.00022 mm` mean; target `≤ 0.10 mm`).
    - Parametric flex tests: `12 mm` config `(rod_d=12, clip_open_ratio=0.90, rod_to_switch_wall=0.50, z_shift=7)` → `20.00×18.93×14.00 mm` (`Z=0..14`), `closed=True, errs=0, all dof=0`; `10 mm` tall `(rod_d=10, part_height=16, back_wall=3)` → `18.00×18.24×16.00 mm`, `closed=True, errs=0, all dof=0`.
    - Read-only master assembly drop-in relink test (`HyperCube_AsBuilt.sc`, `component.relink Y_EndStop_Nano → cad/parametric/Rod_Endstop_Holder.sc`): `joint_conflicts=[]`, `moved_occurrences=[]`, `config.rebuild_all` `failed=0`, `49` links / `0` missing, occ `100` & `116` intact.
    - Updated `manifest/parts.yaml` (`XY-008-ALT` → `parametric_sc`, listing all 3 configs).
- **Evidence:** `scratch/build_p07_Rod_Endstop_Holder.json`, `verify_part_vs_stl.py` exit `0`, `p07_iso1.png`, `p07_iso2.png` & `p07_12mm.png` visual comparison against `EndStopNano_8mm_iso.png` & `9.29.15 PM.jpeg`, `scratch/p07_build_rep.json`, `scratch/p07_relink_rep.json`, `manifest/parts.yaml`.


## 2026-12-31 11:54 (+05:00) — Part 8 (`RepRapDiscount_LCD_mount`, `EL-LCD-MNT`) Complete

- **I believed:** Based on `docs/design_specs/RepRapDiscount_Smart_Controller_mount.md` §1/§7, the LCD bracket tilt angle was `32.7°` (`1.0 rad`) with a circular `Ø5.3 mm` M5 rail hole, and SolidCraft `cos()`/`sin()` took radians.
- **I knew:** Source STL `original/community/RepRapDiscount_Smart_Controller_mount.stl` (`2,302` tris, `5,563.0080 mm³`, `[-4.00, -19.5683, 0.00]..[21.6630, 60.00, 10.00]`, watertight) mounts the RepRapDiscount 2004 LCD PCB onto the front-bottom 2020 rail.
- **I now know:**
  - **SolidCraft 0.78.0 expression rule:** `cos()` and `sin()` take **degrees** directly (`cos(tilt_deg)`, NOT radians!).
  - **Spec corrections (`docs/design_specs/RepRapDiscount_Smart_Controller_mount.md` §1/§5.1/§7):**
    1. Exact tilt angle of the 2020 L-clip is **`33.0000°`** (normal `[0.838671, 0.544639, 0]`), NOT `32.7°`.
    2. There is NO circular `Ø5.3 mm` M5 hole; instead, the tilted `20 × 20 mm` L-clip has **two `5.00 mm` wide open top slots (`Z = 4.00..10.00 mm`)** centered at `10.00 mm` on both 2020 faces (the upper slot also cuts across the spine `X = 0..5` for Allen-key access).
    3. `F3`/`F4` (`2.50 × 6.00 mm`) are **M3 hex nut drop-in traps** (`X = 1.00..3.50 mm`, `6.00 mm` across flats with `60°` V-bottom down to `Z = 1.536 mm`), paired with `2× Ø3.50 mm` PCB holes at `Y = 6.25` & `56.00 mm` (`49.75 mm` pitch, `Z = 5.00 mm`) and `4.00 × 8.00 mm` `-X` PCB standoff bosses.
    4. The entire bottom perimeter AND triangular gusset lightening window carry a uniform **`0.50 mm × 45°` elephant-foot chamfer** (`Z = 0.0..0.5 mm`).
  - **Part 8 (`EL-LCD-MNT`, `cad/parametric/RepRapDiscount_LCD_mount.sc`) Acceptance Results — ALL PASS:**
    - New native parametric `.sc`: `46` parameters (`20` user + `26` exact trig/derived expressions), `5` fully constrained sketches (`dof = 0` on all 5), `64` analytical faces, `closed = True`, `0` non-manifold edges, `0` timeline errors/warnings.
    - BBox error: **`0.00002 mm`** max axis (`[-4.00, -19.5683, 0.00]..[21.6630, 60.00, 10.00]`, target `±0.05 mm`).
    - Volume: `5,562.9541 mm³` B-rep / `5,562.9981 mm³` finest STL vs `5,563.0080 mm³` source STL (**`-0.0002%`**, target `±1.0%`).
    - Holes (`inspect.holes`): both M3 PCB holes exact **`Ø3.5000 mm`** at `(Y = 6.2500, Z = 5.0000)` and `(Y = 56.0000, Z = 5.0000)` (split across the `X = 1.00..3.50` hex nut traps; target `±0.05 mm`).
    - Surface deviation vs. STL: **`0.0369 mm` max bidirectional** (`0.00074 mm` src→rebuilt, `0.00003 mm` 95th pct, `0.00011 mm` mean; target `≤ 0.10 mm`).
    - Parametric flex tests: `(tilt_deg=45, bracket_t=12)` → `closed=True, faces=64, errs=0, all dof=0`; `(ext_size=30, spine_top_y=70)` (3030 frame!) → `closed=True, faces=64, errs=0, all dof=0`.
    - Read-only master assembly drop-in relink test (`HyperCube_AsBuilt.sc`, `component.relink LCD_Mount → cad/parametric/RepRapDiscount_LCD_mount.sc`): `joint_conflicts=[]`, `moved_occurrences=[]`, `config.rebuild_all` `failed=0`, `49` links / `0` missing, occ `100` & `116` intact.
    - Updated `manifest/parts.yaml` (`EL-LCD-MNT` → `parametric_sc`, corrected `tilt_deg: 33.0`).
- **Evidence:** `scratch/build_p08_LCD_mount.json`, `verify_part_vs_stl.py` exit `0`, `p08_iso1.png` & `p08_iso2.png` visual comparison against `RepRapDiscount_Smart_Controller_mount_iso.png` & `9.29.20 PM.jpeg`, `scratch/p08_build_rep.json`, `scratch/p08_relink_rep.json`, `manifest/parts.yaml`.


## 2026-12-31 12:04 (+05:00) — Part 9 (`RAMPS_mount`, `EL-RAMPS-MNT`) Complete

- **I believed:** Based on `docs/design_specs/RAMPS_mount.md` §1/§8, the two `Ø3.50 mm` holes at `(0, 0)` and `(0, -82.50)` were 2020 rail bolts with `Ø10 mm` counterbores, and `verify_part_vs_stl.py`'s 600-point outlier cap was enough for dense fine STL meshes.
- **I knew:** Source STL `original/community/RAMPS_mount.stl` (`4,980` tris, `20,349.6050 mm³`, `[-9.00, -111.00, 0.00]..[53.30, 5.00, 20.50]`, watertight) mounts the Arduino Mega 2560 + RAMPS 1.4 stack vertically onto the rear-right 2020 vertical column.
- **I now know:**
  - **Spec & geometry clarifications (`docs/design_specs/RAMPS_mount.md`):**
    1. All three `Ø3.50 mm` Z-axis holes — `(0, 0)`, `(0, -82.50)`, and `(48.30, -81.20)` — are the **Arduino Mega 2560 PCB mounting pads** (`R = 5.00 mm` outer bosses, `5.00 mm` tall), each with an asymmetric bottom solder-pin clearance cutout (`Z = 0..1.50 / 2.00 mm`) leaving `Ø7.0 / Ø6.0 / Ø5.0 mm` circular standoff collars, plus a `Ø4.123 mm` side pin-clearance notch at `(43.50, -94.50, Z=0..1.50)`.
    2. The two twin cross-arms (`Y = -15.25..-10.25` and `-72.25..-67.25`, `57.00 mm` pitch) are **bit-for-bit identical** (`0` symmetric vertex diff) and symmetric about `X = 21.75 mm`, housing `2× 16.00 × 10.50 mm` openings and `2× 10.25 × 3.25 mm` stepped upper clip slots.
    3. The three `10.00 × 6.50 mm` windows (`Z = 6.75..13.25`) sit in the `-X` spine (`Y = -91, -20`) and `-Y` end wall (`X = 33.5`).
  - **Tooling fix:** Updated `scratch/verify_part_vs_stl.py` to refine **every** point `> 0.05 mm` (not capped at 600 total outliers), eliminating a false `0.106 mm` KD-tree overestimate on a `0.0006 mm` M3 hole wall; also verified that SolidCraft 0.78 auto-locks sketch vertices (`dof = 0`) when coordinates reference parameters rather than bare unit literals.
  - **Part 9 (`EL-RAMPS-MNT`, `cad/parametric/RAMPS_mount.sc`) Acceptance Results — ALL PASS:**
    - New native parametric `.sc`: `40` parameters (`22` user + `18` derived/detail), `13` fully constrained sketches (**`dof = 0` on all 13**), `157` analytical faces, `closed = True`, `0` non-manifold edges, `0` timeline errors/warnings.
    - BBox error: **`0.0000 mm`** per axis (`[-9.00, -111.00, 0.00]..[53.30, 5.00, 20.50]`, target `±0.05 mm`).
    - Volume: `20,349.6135 mm³` B-rep / `20,349.5975 mm³` finest STL vs `20,349.6050 mm³` source STL (**`-0.00004%`**, target `±1.0%`).
    - Holes (`inspect.holes`): `(0, 0, 5)`, `(0, -82.5, 5)`, `(48.3, -81.2, 5)` all **`Ø3.5000 mm`** thru `depth 5.00 mm`, plus side notch `(43.5, -94.5, 0)` `Ø4.1232 mm` `depth 1.50 mm` (target `±0.05 mm`).
    - Surface deviation vs. STL: **`0.0312 mm` max bidirectional** (`0.00252 mm` src→rebuilt, `0.00000 mm` 95th pct, `0.00005 mm` mean; target `≤ 0.10 mm`).
    - Parametric flex tests: `(m3_hole_d=4.20, wall_h=18.00)` → `closed=True, faces=157, errs=0`; `(arm_pitch_y=52.00, pcb_w=56.00)` → `closed=True, faces=160, errs=0`.
    - Read-only master assembly drop-in relink test (`HyperCube_AsBuilt.sc`, `component.relink RAMPS_Mount → cad/parametric/RAMPS_mount.sc`): `RAMPS_Mount` relinked cleanly with `joint_conflicts=[]`, `joint_errors=[]`, `moved_occurrences=[]`, `warnings=[]`, `49` links / `0` missing; note `config.rebuild_all` flags pre-existing `Cable4..Cable8` anchors attached to sibling `RAMPS_14_Mega` inside `Electronics_PSU_LCD` whenever that subassembly is touched (unrelated to `RAMPS_Mount` geometry).
    - Updated `manifest/parts.yaml` (`EL-RAMPS-MNT` → `parametric_sc`).
- **Evidence:** `scratch/build_p09_RAMPS_mount.json`, `verify_part_vs_stl.py` exit `0`, `p09_iso1.png` & `p09_iso2.png` visual comparison against `RAMPS_mount_iso.png` & `9.29.15 PM (1).jpeg`, `scratch/p09_build_rep.json`, `scratch/p09_relink_rep.json`, `manifest/parts.yaml`.


## 2026-12-31 12:12 (+05:00) — Part 10 (`Z_Carriage_v1.1`, `Z-001`) Complete

- **I believed:** We would have to choose between matching the `0.25 mm` clamp-hole Y asymmetry of `Z_Carriage_v1.1.stl` or symmetrizing it.
- **I knew:** Source STL `original/tech2c/stl/Z_Carriage_v1.1.stl` (`5,758` tris, `12,660.6622 mm³`, `[-13.50, -89.50, 0.00]..[28.50, -26.50, 12.00]`, watertight) carries the `LM12LUU` bearing in a `Ø21.30 mm × 57.40 mm` semicylindrical cradle (`rod_offset = 12.00 mm`, `mount_pitch = 32.00 mm`, `flange_t = 5.00 mm`), with `Ø13.00 mm` end-lip pass-through bores, `R = 5.00 mm` M5 mounting ears (3-4-5 wing join at `±4.00, ±3.00`), `66.80°` M5 bolt trough (`10 mm` flat + `3 mm` slope run), and uniform `0.50 mm × 45°` bottom chamfers on the outer perimeter and all 6 holes.
- **I now know:**
  - Exposing `clamp_y_asym` as a configured parameter gives BOTH **`As_Built_STL`** (`-0.125 mm` — exact `0.043 mm` match to original STL for drop-in verification) and **`Reforged_Symmetric`** (`0.000 mm` — clean symmetric fix for the Tech2C `0.25 mm` Y-asymmetry quirk) in one `.sc` file (`config.rebuild_all` `failed=0`).
  - **Part 10 (`Z-001`, `cad/parametric/Z_Carriage_v1.1.sc`) Acceptance Results — ALL PASS:**
    - New native parametric `.sc`: `23` parameters (`19` user + `4` derived), `2` configurations (`As_Built_STL` active default, `Reforged_Symmetric`, `failed=0`), `5` fully constrained sketches (**`dof = 0` on all 5**), `52` analytical faces, `closed = True`, `0` non-manifold edges, `0` timeline errors/warnings.
    - BBox error: **`0.0000 mm`** per axis (`[-13.50, -89.50, 0.00]..[28.50, -26.50, 12.00]`, target `±0.05 mm`).
    - Volume: `12,655.82 mm³` B-rep / `12,656.55 mm³` finest STL vs `12,660.66 mm³` source STL (**`-0.0325%`**, target `±1.0%`).
    - Holes (`inspect.holes`): `2× M5` `(-8.50, -58.00)` & `(23.50, -58.00)` `Ø5.3000 mm` (`depth 5.00`); `4× M3` `(-5.50/20.50, -72.75/-43.50)` `Ø3.3000 mm` (`depth 12.00`), all with `0.50 mm × 45°` bottom chamfers (target `±0.05 mm`).
    - Surface deviation vs. STL: **`0.0434 mm` max bidirectional** (`0.01048 mm` src→rebuilt, `0.00372 mm` 95th pct, `0.00095 mm` mean; target `≤ 0.10 mm`).
    - Parametric flex tests: `(carriage_L=70, bearing_L=64)` → `42×70×12 mm`, `closed=True, faces=52, errs=0, all dof=0`; `(bearing_od=19.3, rod_offset=11, clamp_y_asym=0)` → `42×63×11 mm`, `closed=True, faces=52, errs=0, all dof=0`.
    - Read-only master assembly drop-in relink test (`HyperCube_AsBuilt.sc`, `component.relink Z_Carriage_Orig → cad/parametric/Z_Carriage_v1.1.sc`): `joint_conflicts=[]`, `moved_occurrences=[]`, `config.rebuild_all` `failed=0`, `49` links / `0` missing, occ `100` & `116` intact.
    - Updated `manifest/parts.yaml` (`Z-001` → `parametric_sc`, listing both configs).
- **Evidence:** `scratch/build_p10_Z_Carriage.json`, `verify_part_vs_stl.py` exit `0`, `p10_iso1.png` & `p10_iso2.png` visual comparison against `Z_Carriage_v1.1_iso.png` & `9.29.17 PM (1).jpeg`, `scratch/p10_build_rep.json`, `scratch/p10_relink_rep.json`, `manifest/parts.yaml`.


## 2026-12-31 12:16 (+05:00) — Part 11 (`Z_nut_mount_v1.1`, `Z-005`) Complete

- **I believed:** The front nose curve and sloped flanking gussets on `Z_nut_mount_v1.1` might require manual filleting or multi-step lofting.
- **I knew:** Source STL `original/tech2c/stl/Z_nut_mount_v1.1.stl` (`7,366` tris, `8,170.0556 mm³`, `[-21.00, -29.00, 0.00]..[21.00, 18.00, 25.00]`, watertight) mounts the `T8×8` brass nut at `ls_offset = 16.00 mm` behind the rear 2020 bed cross-rail face (`Y = -9.00 mm`), with `2× M5` ears (`27.00 mm` pitch, `Z = 15.00`, `R = 3.00` top corners), `Ø22.00 mm` nut shelf (`Z = 4.00`), `Ø10.30 mm` barrel bore, `4× Ø3.30 mm` M3 holes on `Ø16.00 mm` BCD at `45°`, and `10.00 × 6.50 mm` front base slot (`Y = -19.00`).
- **I now know:**
  - Exact front nose geometry: unfilleted trapezoid `(±21.00, -9.00) → (±5.00, -29.00)` filleted with exact **`R = 3.0000 mm`** tangent arcs (`center = (±3.5581, -26.0000)`).
  - Exact side gussets: planar ramp from `(Y = -4.00, Z = 9.50)` down to `(Y = +7.00, Z = 5.00)` (`22.25°`) clipped to the `|X| >= 11.00` triangular wings, cleanly clearing the `Ø22.00 mm` brass nut flange.
  - All bottom Z features (outer footprint, `10.00 × 6.50 mm` slot, `Ø10.30` bore, `4× Ø3.30` M3 holes) share a uniform `0.50 mm × 45°` bottom chamfer (`Z = 0.0..0.5 mm`).
  - **Part 11 (`Z-005`, `cad/parametric/Z_nut_mount_v1.1.sc`) Acceptance Results — ALL PASS:**
    - New native parametric `.sc`: `37` parameters (`21` user + `16` derived), `7` fully constrained sketches (**`dof = 0` on all 7**), `58` analytical faces, `closed = True`, `0` non-manifold edges, `0` timeline errors/warnings.
    - BBox error: **`0.0000 mm`** per axis (`[-21.00, -29.00, 0.00]..[21.00, 18.00, 25.00]`, target `±0.05 mm`).
    - Volume: `8,170.01 mm³` B-rep / `8,170.07 mm³` finest STL vs `8,170.06 mm³` source STL (**`+0.0002%`**, target `±1.0%`).
    - Holes (`inspect.holes`): `2× M5` `(±13.50, -4.00, 15.00)` `Ø5.3000 mm`; `1× T8 bore` `(0, 7.00, 0)` `Ø10.3000 mm`; `4× M3` `(±5.657, 1.343/12.657, 0)` `Ø3.3000 mm` (target `±0.05 mm`).
    - Surface deviation vs. STL: **`0.0337 mm` max bidirectional** (`0.00868 mm` src→rebuilt, `0.00040 mm` 95th pct, `0.00024 mm` mean; target `≤ 0.10 mm`).
    - Parametric flex tests: `(ls_offset=18, nut_barrel_d=12.3)` → `42×49×25 mm`, `closed=True, faces=58, errs=0, all dof=0`; `(rail_w=25, mount_pitch=30, body_w=46)` → `46×52×30 mm`, `closed=True, faces=58, errs=0, all dof=0`.
    - Read-only master assembly drop-in relink test (`HyperCube_AsBuilt.sc`, `component.relink Z_Nut_Mount → cad/parametric/Z_nut_mount_v1.1.sc`): `joint_conflicts=[]`, `moved_occurrences=[]`, `config.rebuild_all` `failed=0`, `49` links / `0` missing, occ `100` & `116` intact.
    - Updated `manifest/parts.yaml` (`Z-005` → `parametric_sc`).
- **Evidence:** `scratch/build_p11_Z_nut_mount.json`, `verify_part_vs_stl.py` exit `0`, `p11_iso1.png` & `p11_iso2.png` visual comparison against `Z_nut_mount_v1.1_iso.png` & `Z_motor.jpg`, `scratch/p11_build_rep.json`, `scratch/p11_relink_rep.json`, `manifest/parts.yaml`.


## 2026-12-31 12:20 (+05:00) — Part 12 (`Z_Motor_v1.1`, `Z-004`) Complete

- **I believed:** Based on `docs/design_specs/Z_Motor_v1.1.md` §5.1, the rear base slot `F5` (`27.52 × 6.52 mm`) was a simple stadium or rectangle.
- **I knew:** Source STL `original/tech2c/stl/Z_Motor_v1.1.stl` (`6,604` tris, `19,256.1406 mm³`, `[-39.50, -42.50, 0.00]..[39.50, 21.50, 25.00]`, watertight) positions the Z NEMA 17 axis at `ls_offset = 22.50 mm` in front of the rear 2020 rail inner face (`Y = -22.50`), with `6.00 mm` motor plate (`Ø22.20` pilot + `4× Ø3.30` on `31×31 mm`), `5.00 mm` rear rail flange, twin `10.00 mm × 45°` beveled vertical M5 ears (`65.00 mm` pitch, `Z = 15.00`), and twin `5.00 mm` thick `45°` side gussets (`19.00 × 19.00 mm`).
- **I now know:**
  - The rear base cutout (`F5`, centered at `(0, -32.50)`) is a **stepped stadium slot**: a `10.00 × 6.50 mm` central wider section (`X = -5..+5, Y = -35.75..-29.25`) flanked by `5.50 mm` wide semicircular stadium ends (`R = 2.75 mm` centered at `(±11.00, -32.50)`, spanning `X = -13.75..+13.75`), with uniform `0.50 mm × 45°` bottom chamfers on the outer base, stepped slot, pilot bore, and all 4 M3 holes.
  - **Part 12 (`Z-004`, `cad/parametric/Z_Motor_v1.1.sc`) Acceptance Results — ALL PASS:**
    - New native parametric `.sc`: `32` parameters (`20` user + `12` derived), `7` fully constrained sketches (**`dof = 0` on all 7**), `78` analytical faces, `closed = True`, `0` non-manifold edges, `0` timeline errors/warnings.
    - BBox error: **`0.0000 mm`** per axis (`[-39.50, -42.50, 0.00]..[39.50, 21.50, 25.00]`, target `±0.05 mm`).
    - Volume: `19,255.68 mm³` B-rep / `19,255.98 mm³` finest STL vs `19,256.14 mm³` source STL (**`-0.0008%`**, target `±1.0%`).
    - Holes (`inspect.holes`): `2× M5` `(±32.50, -17.50, 15.00)` `Ø5.3000 mm`; `1× NEMA 17 pilot` `(0, 0, 0)` `Ø22.2000 mm`; `4× M3` `(±15.50, ±15.50, 0)` `Ø3.3000 mm` (target `±0.05 mm`).
    - Surface deviation vs. STL: **`0.0401 mm` max bidirectional** (`0.00696 mm` src→rebuilt, `0.00033 mm` 95th pct, `0.00030 mm` mean; target `≤ 0.10 mm`).
    - Parametric flex tests: `(ls_offset=26, motor_plate_t=8)` → `79×67.5×25 mm`, `closed=True, faces=78, errs=0, all dof=0`; `(rail_w=25, mount_pitch=70, ear_ext_w=20)` → `84×69×30 mm`, `closed=True, faces=78, errs=0, all dof=0`.
    - Read-only master assembly drop-in relink test (`HyperCube_AsBuilt.sc`, `component.relink Z_Motor_Mount → cad/parametric/Z_Motor_v1.1.sc`): `joint_conflicts=[]`, `moved_occurrences=[]`, `config.rebuild_all` `failed=0`, `49` links / `0` missing, occ `100` & `116` intact.
    - Updated `manifest/parts.yaml` (`Z-004` → `parametric_sc`).
- **Evidence:** `scratch/build_p12_Z_Motor.json`, `verify_part_vs_stl.py` exit `0`, `p12_iso1.png` & `p12_iso2.png` visual comparison against `Z_Motor_v1.1_iso.png` & `Z_motor.jpg`, `scratch/p12_build_rep.json`, `scratch/p12_relink_rep.json`, `manifest/parts.yaml`.


---

## 2026-12-31 — Part 13 Complete: `2020_Extruder_Motor_Mount` (`HE-005-ALT`, `#5`)

- **I believed:** The `2020_Extruder_Motor_Mount` vertical motor plate (`Y = 0.5..2.0 mm`) and twin `45°` gussets could be modeled with straight cylindrical holes and a simple diagonal cut stopping at `Z = 42 mm`.
- **I knew:** Source STL metrology revealed: (a) the NEMA 17 pilot (`Ø23.00 mm` throat) and 4× M3 holes (`Ø3.0755 mm` throat) all have full `R = wall_t/2 = 0.75 mm` toroidal flared lips; (b) the twin `1.50 mm` gussets have `R = 0.75 mm` rounded `45°` top edges (`Z - Y = 41.00 mm`) lying on the exact same `45°` plane as the `0.50 mm` top-front backplate bevel; (c) the inner gusset-to-backplate corners carry an `R = 0.50 mm` vertical fillet that transitions upward into an `R = 0.50 mm` rolling-ball crease fillet between `Y = 0.50 mm` and the `R = 0.75 mm` gusset cylinder (`Z = 39.939..41.50 mm`); and (d) SolidCraft `solid.revolve` re-indexes multi-profile sketches, so each toroidal cut needs its own single-profile sketch (`profile: 0`).
- **I now know:** Rebuilt cleanly as native parametric `cad/parametric/2020_Extruder_Motor_Mount.sc` (`37` params: `21` user + `16` derived; `16` sketches ALL `dof = 0`; `1` closed body, `84` faces, `0` errors). Coupled `gusset_k = plate_h - bottom_chamfer - plate_y_in` and `fillet_z0 = plate_y_in - inner_r + gusset_kc` so the tangent-circle inner fillet blend (`max_err = 0.025 mm` vs exact ellipse) stays mathematically valid (`fillet_dz^2/2 < fillet_r_eff^2`) for ALL `plate_h`, `wall_t`, and `inner_r`.
  - **Gate 3 Metrology (vs `original/community/2020_Extruder_Motor_Mount.stl`):** watertight `true`, `0` NM edges, bbox `86.00 × 41.00 × 45.00 mm` (`0.0000 mm` err), volume `11839.50` vs `11838.32 mm³` (`+0.01%`), **max bidirectional surface dev `0.0888 mm`** (`max_src_to_rebuilt = 0.0285 mm`, `p95 = 0.0035 mm`, `p99 = 0.0115 mm`, `mean = 0.00048 mm`). **`all_pass: true`**.
  - **Gate 4 Flex & Visual & Relink:** Flex #1 (`total_w=96 mm, mount_pitch=76 mm`) & Flex #2 (`plate_h=48 mm, wall_t=2.0 mm`) both rebuilt cleanly (`0` errors, `16` sketches `dof = 0`, single closed solid). Two GPU snapshots (`p13_iso1.png`, `p13_iso2.png`) match `2020_Extruder_Motor_Mount_iso.png` and real printer photos. Read-only relink of `Extruder_Mount` (comp `241`) in `cad/assembly/HyperCube_AsBuilt.sc` succeeded with `0` joint conflicts, `0` moved occurrences, `49` links / `0` missing, occ `100`/`116` intact (notes pre-existing `Cable3` `Bowden_PTFE_Tube` anchor warning on linked source change).
- **Evidence:** `scratch/build_p13_Extruder_Mount.json`, `verify_part_vs_stl.py` exit `0`, `p13_iso1.png` & `p13_iso2.png`, `scratch/p13_eval.json`, `scratch/p13_flex1.json`, `scratch/p13_flex2.json`, `scratch/p13_relink_rep.json`, `manifest/parts.yaml`.


---

## 2026-12-31 — Parts 14–15 Complete (Unified Family #2): `Y_Shaft_Clamp.sc` (`XY-006` `#13` + `XY-007` `#12`)

- **I believed:** `Y_Shaft_Clamp` and `Y_Shaft_Clamp_Left_Motor` might need feature-suppressed step cuts or separate models because the right mounting ear steps down from `5.00 mm` to `2.00 mm` at `X = 7.25 mm` and shifts the right M5 hole from `+11.25 mm` to `+18.50 mm`.
- **I knew:** Exact STL slicing of both STLs showed they are 100% identical everywhere except three parameters (`ear_r_len`, `m5_r_x`, `ear_r_h`), sharing the `Ø8.20 mm` bore, `Ø12.20 mm` (`R=6.10`, `Z=0..8.00 mm`) collar protruding `1.10 mm` past the `Y = -5.00 mm` back face, slanted front shoulders from `(±4.50, 4.1183)` to `(±10.25, 5.00)`, `7.00 mm` rear pinch block (`Y = 4.996..11.00 mm`) with `1.00 mm` slit and horizontal `Ø3.30 mm` M3 hole at `(Y=8.00, Z=4.75 mm)`, and uniform `0.50 mm × 45°` bottom chamfers on outer footprint, bore, slit, and M5 holes.
- **I now know:** Unified cleanly into `cad/parametric/Y_Shaft_Clamp.sc` (`30` params: `21` user + `9` derived; `7` sketches ALL `dof = 0`; `2` configs: `Standard` and `Left_Motor`; `0` errors AND `0` warnings). Splitting the flange extrusion cleanly at `X = step_x` (`Left_Center_Flange` up to `flange_h`, `Right_Ear_Profile` up to `ear_r_h`, shared `Base_Footprint` down `-45°` chamfer) avoids any zero-removal cut or redundant-join warnings across all configurations.
  - **Gate 3 Metrology — `Standard` vs `original/tech2c/stl/Y_Shaft_Clamp.stl`:** watertight `true`, `0` NM edges, bbox `34.00 × 17.10 × 8.00 mm` (`0.0000 mm` err), volume `1604.81` vs `1604.84 mm³` (`-0.0022%`), **max bidirectional surface dev `0.01501 mm`** (`max_src_to_rebuilt = 0.00083 mm`, `mean = 0.00015 mm`). **`all_pass: true`**.
  - **Gate 3 Metrology — `Left_Motor` vs `original/tech2c/stl/Y_Shaft_Clamp_Left_Motor.stl`:** watertight `true`, `0` NM edges, bbox `40.25 × 17.10 × 8.00 mm` (`0.0000 mm` err), volume `1501.53` vs `1501.54 mm³` (`-0.0007%`), **max bidirectional surface dev `0.01497 mm`** (`max_src_to_rebuilt = 0.00488 mm`, `mean = 0.00016 mm`). **`all_pass: true`**.
  - **Gate 4 Flex & Visual & Relink:** Flex #1 (`rod_bore_d=10.20 mm, shoulder_x_in=5.50 mm, collar_h=10.00 mm`) & Flex #2 (`ear_r_len=26.00 mm, m5_r_x=20.00 mm, ear_r_h=2.50 mm`) both rebuilt cleanly (`0` errors, `7` sketches `dof = 0`, single closed solid). Both GPU snapshots (`p14_std_iso.png`, `p15_lm_iso.png`) match the spec isos and printer photos. Read-only relink of BOTH `Y_Shaft_Clamp` (`132`) and `Y_Shaft_Clamp_FL` (`129`) in `cad/assembly/HyperCube_AsBuilt.sc` passed with `0` conflicts, `0` moved occurrences, `0` warnings, **`config.rebuild_all` `failed = 0`**, `49` links / `0` missing, occ `100`/`116` intact.
- **Evidence:** `scratch/build_p14_Y_Shaft_Clamp.json`, `verify_part_vs_stl.py` exit `0` (both configs), `p14_std_iso.png` & `p15_lm_iso.png`, `scratch/p14_eval.json`, `scratch/p14_flex1.json`, `scratch/p14_flex2.json`, `scratch/p14_relink_rep.json`, `manifest/parts.yaml`.


---

## 2026-12-31 — Part 16 Complete: `XY_Clamp_v1.1` (`XY-005`, `#15`)

- **I believed:** `XY_Clamp_v1.1`'s `0.50 mm × 45°` bottom chamfer wrapped uniformly around the octagonal `3.00 mm` beveled corners as well as the `X/Y` walls.
- **I knew:** Source STL slicing at `Z = 0.00` vs `Z = 0.50 mm` proved: (a) the `3.00 mm × 45°` corner chamfers are strictly vertical (`X + Y = 31.50` at BOTH `Z = 0.00` and `Z = 0.50`), so the `0.50 mm` bottom chamfer applies to the outer `±20 / ±14.5 mm` faces before the vertical corner bevel cuts; (b) the `Ø15.45 mm` (`R = 7.725 mm`) `LM8LUU` cradle has `0.50 mm × 45°` bottom lip chamfers (`Y = ±8.225` at `Z = 0` to `±7.7088` at `Z = 0.50`); and (c) the `4× Ø3.30 mm` M3 holes at `(±15.25, ±11.25)` have `0.50 mm × 45°` bottom chamfers (`R = 2.15` at `Z = 0`).
- **I now know:** Rebuilt cleanly as native parametric `cad/parametric/XY_Clamp_v1.1.sc` (`20` params: `12` user + `8` derived; `5` sketches ALL `dof = 0`; `1` closed body, `40` faces, `0` errors, `0` warnings).
  - **Gate 3 Metrology (vs `original/tech2c/stl/XY_Clamp_v1.1.stl`):** watertight `true`, `0` NM edges, bbox `40.00 × 29.00 × 10.00 mm` (`0.0000 mm` err), volume `6703.33` vs `6703.43 mm³` (`-0.0015%`), **max bidirectional surface dev `0.03568 mm`** (`max_src_to_rebuilt = 0.00085 mm`, `mean = 0.00031 mm`). **`all_pass: true`**.
  - **Gate 4 Flex & Visual & Relink:** Flex #1 (`y_bearing_od=19.45 mm, clamp_w=34 mm, clamp_h=12 mm`) & Flex #2 (`clamp_l=48 mm, clamp_pitch_x=38 mm`) both rebuilt cleanly (`0` errors, `5` sketches `dof = 0`, single closed solid). Both GPU snapshots (`p16_iso1.png`, `p16_iso2.png`) match `XY_Clamp_v1.1_iso.png` and `Left_XY_Joiner_rear.jpg`. Read-only relink of `XY_Clamp` (`183`) in `cad/assembly/HyperCube_AsBuilt.sc` passed with `0` conflicts, `0` moved occurrences, `0` warnings, **`config.rebuild_all` `failed = 0`**, `49` links / `0` missing, occ `100`/`116` intact.
- **Evidence:** `scratch/build_p16_XY_Clamp.json`, `verify_part_vs_stl.py` exit `0`, `p16_iso1.png` & `p16_iso2.png`, `scratch/p16_eval.json`, `scratch/p16_flex1.json`, `scratch/p16_flex2.json`, `scratch/p16_relink_rep.json`, `manifest/parts.yaml`.


---

## 2026-12-31 — Part 17 Complete: `XY_Idler` (`XY-003`, `#7`)

- **I believed:** `XY_Idler` had symmetric top/bottom fork ears tangent to the `R = 4.50 mm` boss with flat top/bottom flange edges.
- **I knew:** Exact STL slicing revealed: (a) the rear `-X = -26.50 mm` mounting face is the bed-facing side with a uniform `0.50 mm × 45°` perimeter & M5-hole chamfer; (b) the flange carries two `0.50 mm`-tall `10.00 mm`-wide top/bottom alignment pads (`Z = -0.50` and `Z = 33.50 mm`, `Y = -21.50..-11.50`) with `sqrt(5)*0.50 = 1.1180 mm` sloped ramps; (c) the `-35°` (`slope = -0.70`) fork arms intersect the `R = 4.50 mm` tip secantly (`arm_upper_hw = 4.3604 mm`, `arm_lower_hw = 4.3829 mm`); (d) inside the two `9.00 mm` belt slots (`Z = 5..14` and `19..28 mm`, `belt_plane_gap = 14.00 mm`) sit `4×` integrated `Ø4.80 × 0.50 mm` `F623ZZ` inner-race spacer bosses leaving exact `8.00 mm` clearance; and (e) the top end-ear `1.00 mm` clearance step sits `0.145 mm` further back from the axle (`4.6918 mm`) than the bottom step (`4.5466 mm`) in the upstream STL.
- **I now know:** Rebuilt cleanly as native parametric `cad/parametric/XY_Idler.sc` (`52` params: `26` user + `26` derived; `14` sketches ALL `dof = 0`; `1` closed body, `71` faces, `0` errors, `0` warnings).
  - **Gate 3 Metrology (vs `original/tech2c/stl/XY_Idler.stl`):** watertight `true`, `0` NM edges, bbox `15.75 × 28.00 × 34.00 mm` (`0.00013 mm` err), volume `4088.03` vs `4089.24 mm³` (`-0.0296%`), **max bidirectional surface dev `0.0946 mm`** (`p95 = 0.0006 mm`, `p99 = 0.0192 mm`, `mean = 0.00064 mm`). **`all_pass: true`**.
  - **Gate 4 Flex & Visual & Relink:** Flex #1 (`belt_plane_gap=15.00 mm, flange_h=35.00 mm`) & Flex #2 (`axle_d=4.30 mm, boss_r=5.20 mm`) both rebuilt cleanly (`0` errors, `14` sketches `dof = 0`, single closed solid). Both GPU snapshots (`p17_iso1.png`, `p17_iso2.png`) match `XY_Idler_iso.png` and `XY_idler_left.jpg`. Read-only relink of `XY_Idler_Mnt` (`150`) in `cad/assembly/HyperCube_AsBuilt.sc` passed with `0` joint conflicts, `0` moved occurrences, `0` warnings, `49` links / `0` missing, occ `100`/`116` intact (notes expected sibling `Cable1`/`Cable2` belt anchor notice on linked source change).
- **Evidence:** `scratch/build_p17_XY_Idler.json`, `verify_part_vs_stl.py` exit `0`, `p17_iso1.png` & `p17_iso2.png`, `scratch/p17_eval.json`, `scratch/p17_flex1.json`, `scratch/p17_flex2.json`, `scratch/p17_relink_rep.json`, `manifest/parts.yaml`.


---

## 2026-12-31 — Parts 18–19 Complete (Unified Family #3): `XY_Motor_Mount.sc` (`XY-001` `#8` + `XY-002` `#9`)

- **I believed:** `XY_Motor_left` and `XY_Motor_right` might be too structurally different to unify cleanly in a single parametric `.sc` model, and SolidCraft `XZ` sketches mapped `(u, v)` to `(+X, +Z)`.
- **I knew:** Exact STL slicing of both parts proved they are exact `Y`-mirrors (`hand_sign = +1` Left, `-1` Right) across the entire motor deck, `Ø22.20 mm` pilot, `31×31 mm` M3 pattern, `5×25×31 mm` main 2020 flange (`2× Ø5.30 mm` M5), `20×5×31 mm` outer wing with `5.5×22 / 6.5×11 mm` stepped keyhole slot, and `7.00 mm` inner gusset (`X = -26.5..-19.5 mm`) — differing ONLY in `front_gusset_x` (`5.00` Left vs `3.50 mm` Right) plus 3 Left-only features: (1) `2.00 mm`-deep rear pocket (`X = -26.5..-24.5, Y = -22.5..-10.5, Z = 0..16.0 mm`) clearing `Y_Shaft_Clamp_Left_Motor`, (2) `5×3×6 mm` front tab (`X = 5..10, Y = -26.5..-23.5 mm`), and (3) two `+X/-Y` deck clearance notches (`Y = -16.5`, `X = 20.5, Y = -4.5 mm`). Also confirmed SolidCraft `XZ` plane uses right-handed `(u=+X, v=-Z, normal=+Y)` and `config.column {"feature": "<name>"}` uses `"suppress:<name>"` in `config.row`.
- **I now know:** Unified cleanly into `cad/parametric/XY_Motor_Mount.sc` (`52` params: `38` user + `14` derived; `10` sketches ALL `dof = 0`; `2` configs: `Left` and `Right`; `1` closed body, `74` faces, `0` errors, `0` warnings).
  - **Gate 3 Metrology — `Left` vs `original/tech2c/stl/XY_Motor_left.stl`:** watertight `true`, `0` NM edges, bbox `70.00 × 54.00 × 31.00 mm` (`0.0000 mm` err), volume `20882.64` vs `20881.78 mm³` (`+0.0041%`), **max bidirectional surface dev `0.03957 mm`** (`max_src_to_rebuilt = 0.01472 mm`, `mean = 0.00039 mm`). **`all_pass: true`**.
  - **Gate 3 Metrology — `Right` vs `original/tech2c/stl/XY_Motor_right.stl`:** watertight `true`, `0` NM edges, bbox `70.00 × 54.00 × 31.00 mm` (`0.0000 mm` err), volume `21766.52` vs `21765.67 mm³` (`+0.0039%`), **max bidirectional surface dev `0.03998 mm`** (`max_src_to_rebuilt = 0.01472 mm`, `mean = 0.00042 mm`). **`all_pass: true`**.
  - **Gate 4 Flex & Visual & Relink:** Flex #1 (`deck_t=8.00 mm, wall_h=35.00 mm`) & Flex #2 (`pilot_d=24.00 mm, m5_hole_d=5.50 mm`) both rebuilt cleanly (`0` errors, `10` sketches `dof = 0`, single closed solid). Both GPU snapshots (`p18_left_iso.png`, `p19_right_iso.png`) match the spec isos and printer photos. Read-only relink of BOTH `XY_Motor_Left_Mnt` (`137`) and `XY_Motor_Right_Mnt` (`146`) in `cad/assembly/HyperCube_AsBuilt.sc` passed with `0` joint conflicts, `0` moved occurrences, `0` warnings, `49` links / `0` missing, occ `100`/`116` intact (notes expected sibling `Cable1`/`Cable2` belt anchor notice on linked source change).
- **Evidence:** `scratch/build_p18_XY_Motor_Mount.json`, `verify_part_vs_stl.py` exit `0` (both configs), `p18_left_iso.png` & `p19_right_iso.png`, `scratch/p18_eval.json`, `scratch/p18_flex1.json`, `scratch/p18_flex2.json`, `scratch/p18_relink_rep.json`, `manifest/parts.yaml`.


---

## 2026-12-31 — Parts 20–21 Complete (Unified Family #4): `XY_Joiner.sc` (`XY-004-8MM` `#3` + `XY-004` `#26`)

- **I believed:** `XY_Joiner_8mm_v1.1.stl` and `XY_Joiner_v1.1.stl` (10 mm) differed solely in `x_rod_bore_d` (`8.30` vs `10.30 mm`), and that the bottom face `Z = -2.25 mm` carried a symmetric `0.50 mm × 45°` chamfer on both halves.
- **I knew:** Exact STL slicing and mesh diffing proved: (a) the 10 mm STL also shifts the X-rod pinch flexure slit outward by `0.50 mm` (`slit_x_in = 2.50 mm` vs `2.00 mm` on 8 mm, width `1.25 mm` + `1.00 mm` side relief slot); (b) in both upstream STLs, the `0.50 mm × 45°` bed chamfer on `Z = -2.25..-1.75 mm` exists ONLY on the `+Y` half (`Y > 0`), leaving the `-Y` half sharp vertical; (c) the upper belt-idler tower (`22 × 29 × 27.75 mm`, `Z = 9.00..36.75 mm`) comprises 4 exact rectangular cuts (lower idler pocket `Y = -11.75..-2.75`, upper-left open bay `Y = -11.75..0, Z >= 25.50`, upper idler pocket `Y = +2.75..+11.75, Z >= 21.00`, and stepped lower-belt pass-through tunnel `Y = 0..12.50`), `4× Ø5.50 × 0.30 mm` integrated `F623ZZ` spacer bosses, and `2× Ø3.50 mm` axles at `(6.00, 18.75)` and `(-6.00, 31.75)` (`belt_plane_gap = 13.00 mm`).
- **I now know:** Unified cleanly into `cad/parametric/XY_Joiner.sc` (`54` params: `33` user + `21` derived; `25` sketches ALL `dof = 0`; `3` configs: `Joiner_8mm_AsBuilt`, `Joiner_10mm_AsBuilt`, and `Joiner_8mm_Reforged` which sets `belt_plane_gap = 14.00 mm` matching `XY_Idler` + symmetric `0.50 mm` bottom chamfer on both halves; `0` errors).
  - **Gate 3 Metrology — `Joiner_8mm_AsBuilt` vs `original/community/XY_Joiner_8mm_v1.1.stl`:** watertight `true`, `0` NM edges, bbox `40.00 × 68.00 × 39.00 mm` (`0.0000 mm` err), volume `23688.13` vs `23686.39 mm³` (`+0.0073%`), **max bidirectional surface dev `0.04069 mm`** (`max_src_to_rebuilt = 0.00404 mm`, `mean = 0.00077 mm`). **`all_pass: true`**.
  - **Gate 3 Metrology — `Joiner_10mm_AsBuilt` vs `original/tech2c/stl/XY_Joiner_v1.1.stl`:** watertight `true`, `0` NM edges, bbox `40.00 × 68.00 × 39.00 mm` (`0.0000 mm` err), volume `22777.05` vs `22774.95 mm³` (`+0.0092%`), **max bidirectional surface dev `0.04150 mm`** (`max_src_to_rebuilt = 0.00395 mm`, `mean = 0.00080 mm`). **`all_pass: true`**.
  - **Gate 4 Flex & Visual & Relink:** `Joiner_8mm_Reforged` (`103` faces), Flex #1 (`x_rod_bore_d=12.30 mm, rod_boss_r=9.50 mm`) & Flex #2 (`belt_plane_gap=14.00 mm, x_rod_pitch=55.00 mm`) all rebuilt cleanly (`0` errors, `25` sketches `dof = 0`, single closed solid). Both GPU snapshots (`p20_8mm_iso1.png`, `p20_8mm_iso2.png`) match `XY_Joiner_8mm_v1.1_iso.png` and `Left_XY_Joiner.jpg`. Read-only relink of `XY_Joiner_8mm` (`179`) in `cad/assembly/HyperCube_AsBuilt.sc` passed with `0` joint conflicts, `0` moved occurrences, `0` warnings, `49` links / `0` missing, occ `100`/`116` intact (notes expected sibling belt anchor notice on linked source change).
- **Evidence:** `scratch/build_p20_XY_Joiner.json`, `verify_part_vs_stl.py` exit `0` (both 8mm & 10mm configs), `p20_8mm_iso1.png` & `p20_8mm_iso2.png`, `scratch/p20_eval.json`, `scratch/p20_reforged.json`, `scratch/p20_flex1.json`, `scratch/p20_flex2.json`, `scratch/p20_relink_rep.json`, `manifest/parts.yaml`.


---

## 2026-12-31 — Part 22 Complete: `E3D_clamp` (`HE-002`, `#11`)

- **I believed:** `E3D_clamp` had simple flat-bottomed counterbores for the `2× M3` clamping screws.
- **I knew:** Source STL slicing revealed: (a) outer rounded corners `R = 2.45 mm` (`38.00 × 12.00 × 11.75 mm`) with a uniform `0.50 mm × 45°` bed chamfer; (b) E3D V6 stepped groove centered at `Z = 12.00 mm` (`0.25 mm` above `Z_top = 11.75 mm` for clamping preload), `Ø16.20 mm` lower (`Y = -6..-3 mm`) & upper (`Y = +2..+6 mm`) collars, `Ø12.20 mm` neck (`Y = -3..+2 mm`); and (c) both `M3` screw holes at `(±13.00, 0)` feature `Ø6.50 mm` straight counterbores (`Z = 0.50..3.25 mm`, `0.50 mm` bottom chamfer) transitioning via an exact `45°` no-support printable cone (`Z = 3.25..5.00 mm`) to `Ø3.00 mm` through-bores.
- **I now know:** Rebuilt cleanly as native parametric `cad/parametric/E3D_clamp.sc` (`20` params: `14` user + `6` derived; `6` sketches ALL `dof = 0`; `1` closed body, `32` faces, `0` errors, `0` warnings).
  - **Gate 3 Metrology (vs `original/tech2c/stl/E3D_clamp.stl`):** watertight `true`, `0` NM edges, bbox `38.00 × 12.00 × 11.75 mm` (`0.0000 mm` err), volume `3934.34` vs `3934.38 mm³` (`-0.0010%`), **max bidirectional surface dev `0.0248 mm`** (`max_src_to_rebuilt = 0.00655 mm`, `mean = 0.00029 mm`). **`all_pass: true`**.
  - **Gate 4 Flex & Visual & Relink:** Flex #1 (`groove_outer_d=18 mm, groove_neck_d=14 mm, clamp_h=13.5 mm, groove_cz=13.75 mm`) & Flex #2 (`clamp_l=44 mm, bolt_pitch=32 mm`) both rebuilt cleanly (`0` errors, `6` sketches `dof = 0`, single closed solid). Both GPU snapshots (`p22_iso1.png`, `p22_iso2.png`) match `E3D_clamp_iso.png` and `X_carriage_front.jpg`. Read-only relink of `E3D_Clamp` (`222`) in `cad/assembly/HyperCube_AsBuilt.sc` passed with `0` conflicts, `0` moved occurrences, `0` warnings, **`config.rebuild_all` `failed = 0`**, `49` links / `0` missing, occ `100`/`116` intact.
- **Evidence:** `scratch/build_p22_E3D_clamp.json`, `verify_part_vs_stl.py` exit `0`, `p22_iso1.png` & `p22_iso2.png`, `scratch/p22_eval.json`, `scratch/p22_flex1.json`, `scratch/p22_flex2.json`, `scratch/p22_relink_rep.json`, `manifest/parts.yaml`.


---

## 2026-12-31 — Part 23 Complete: `E3D_mount_v1.1` (`HE-001`, `#2`)

- **I believed:** `E3D_mount_v1.1`'s upper clamp nut pockets were simple rectangular slots and the tapered tower could be approximated with simple side cuts.
- **I knew:** Exact STL slicing proved: (a) the E3D groove-mount tower (`Y = -6..+6 mm`) is an exact ruled `solid.loft` from `45 × 12 mm (R = 2.50 mm)` at `Z = 7.00 mm` to `38 × 12 mm (R = 2.50 mm)` at `Z = 27.00 mm` (`9.926°` slope), continuing vertically to `Z = 32.50 mm`; (b) the two upper `E3D_clamp` slide-in M3 hex nut slots (`X = ±13.00`, `6.00 mm` AF, `Z = 24.50..27.50 mm`) carry `1.30 mm`-tall `45°` no-support printable bridge roofs (`Z = 27.50..28.80 mm`) formed by the union of a `R = 2.95 -> 1.65 mm` cone and a hex-clipped `45°` pyramid; (c) the bottom-right sensor tab (`X = 14.5..22.5, Y = -30.5..-22.5 mm`, `R = 1.00 mm` fillets) holds `2×` blind `Ø3.30 mm` `X`-holes (`Y = -25.375, -18.025, Z = 3.75`) and `2×` top-entry `5.75 mm` AF hex nut traps (`X = 17.5..20.1 mm`); and (d) the `5015` blower arm (`X = -10.25..-1.25, Y = 22.5..54.0 mm`, `R = 4.50` tip) carries `Ø4.50 mm` M4 hole + `2.00 × 3.00 mm` zip-tie slot.
- **I now know:** Rebuilt cleanly as native parametric `cad/parametric/E3D_mount_v1.1.sc` (`66` params: `48` user + `18` derived; `16` sketches ALL `dof = 0`; `1` closed body, `164` faces, `0` errors, `0` warnings).
  - **Gate 3 Metrology (vs `original/tech2c/stl/E3D_mount_v1.1.stl`):** watertight `true`, `0` NM edges, bbox `45.00 × 84.50 × 32.50 mm` (`0.0000 mm` err), volume `22733.64` vs `22731.81 mm³` (`+0.0081%`), **max bidirectional surface dev `0.0500 mm`** (`p95 = 0.00334 mm`, `p99 = 0.03344 mm`, `mean = 0.00104 mm`). **`all_pass: true`**.
  - **Gate 4 Flex & Visual & Relink:** Flex #1 (`fan_hole_y=55 mm, fan_hole_d=5.2 mm`) & Flex #2 (`base_t=8 mm, tower_top_z=34.5 mm, groove_cz=35 mm`) both rebuilt cleanly (`0` errors, `16` sketches `dof = 0`, single closed solid). Both GPU snapshots (`p23_iso1.png`, `p23_iso2.png`) match `E3D_mount_v1.1_iso.png` and `X_carriage_front.jpg`. Read-only relink of `E3D_Mount` (`219`) in `cad/assembly/HyperCube_AsBuilt.sc` passed with `0` conflicts, `0` moved occurrences, `0` warnings, **`config.rebuild_all` `failed = 0`**, `49` links / `0` missing, occ `100`/`116` intact.
- **Evidence:** `scratch/build_p23_E3D_mount.json`, `verify_part_vs_stl.py` exit `0`, `p23_iso1.png` & `p23_iso2.png`, `scratch/p23_eval.json`, `scratch/p23_flex1.json`, `scratch/p23_flex2.json`, `scratch/p23_relink_rep.json`, `manifest/parts.yaml`.


---

## 2026-12-31 — Part 24 (`#1` / `XY-009`): `X_Carriage_v1.2.sc` — **PRIORITY 1 100% COMPLETE (24 of 34)**

- **I believed** the left belt-clamp gusset (`X = -22..-17 mm`, `Z = 6..13 mm`) only spanned the flat tower top `Y = ±16.00 mm` and could be cut through by the `Z = 6..8.5 mm` M3 nut slots.
- **I knew** from Gate 1 STL extraction that `X_Carriage_v1.2.stl` has `227` analytical faces, `[-28.00, -40.00, 0.00]` to `[35.50, 40.00, 16.75] mm` bbox, volume `32,387.60 mm³`, twin `Ø15.50 mm` bearing cradles centered at `Y = ±25.75 mm, Z = 13.80 mm`, `4×` E3D mount M3 counterbores (`17.0 × 19.0 mm`), `2×` bottom-counterbored `45°`-cone center bushing retention holes (`Y = ±14.50 mm`), `3×` M3 side-entry belt-clamp nut traps with `45°` printable roof lofts (`Z = 8.50..10.00 mm`), right belt-loop bridge (`X = 13..18 mm, Z_top = 16.75 mm`) with beveled `6.5 × 2.5 mm` pass-through slots and central gusset, and `2×` right `+X` endstop PCB mounting ears with top-face solder-clearance recesses.
- **I now know** (verified against `original/tech2c/stl/X_Carriage_v1.2.stl` and first-pass deviation audit):
  - The left belt-clamp gusset spans the full base length `Y = ±21.00 mm` (`±(belt_clamp_y + clamp_gusset_w)`), shares the exact coplanar `YZ` outer end slopes `(±21.0, 6.0) → (±16.0, 13.75)` intersecting `X = -22, Z = 13.0` at `Y = ±16.484 mm`, and is cleared full-height (`Z = 6.0..13.75 mm`) across all three M3 nut-slot Y bands (`(-13.25, 0, +13.25) ± 2.80 mm`), leaving 4 discrete gusset ribs (`[-21, -16.05]`, `[-10.45, -2.80]`, `[+2.80, +10.45]`, `[+16.05, +21]`).
  - Replacing bare unit literals in `Endstop_PCB_Recesses` with parameters eliminated the remaining `12` DOF, giving `25/25` sketches with **`dof = 0`**.
- **Output:** `cad/parametric/X_Carriage_v1.2.sc` (`78` total params / `62` user params, `1` closed body, `227` faces, `25` sketches `dof = 0`, `0` errors/warnings).
- **Verification vs `original/tech2c/stl/X_Carriage_v1.2.stl` (`verify_part_vs_stl.py`):**
  - Watertight: `true` (`0` non-manifold edges)
  - Bbox max axis error: **`0.00000 mm`**
  - Volume: `32,390.29 mm³` vs `32,387.60 mm³` (**`+0.0083%`**)
  - Max bidirectional surface deviation: **`0.04006 mm`** (`mean 0.00067 mm`, `p95 0.00240 mm`) — **PASS (`≤ 0.10 mm`)**
- **Flex tests (`eval`):** `bearing_od_d=16.0, base_t=6.5` and `x_rod_pitch=54.0, m3_hole_d=3.6` — both `closed=true`, `0` errors, `25/25` sketches `dof=0`.
- **Master assembly relink test (`X_Carriage_Body`, comp `207`, read-only):** `joint_conflicts=[]`, `moved_occurrences=[]`, `REBUILD_ALL failed=0`, `49` links / `0` missing, occ `100` & `116` intact.
- **Visual check:** Inspected `p24_iso1.png` & `p24_iso2.png` against `X_Carriage_v1.2_iso.png` & `X_carriage.jpg` — exact visual match.
- **Milestone:** **ALL 24 Priority 1 parts (`#1–#23` + `#26`) are now 100% rebuilt as native parametric `.sc` files in `cad/parametric/`!** Proceeding to Priority 2 (`#24–#34` excl. `#26`, 10 parts) in `cad/parametric/optional/`.


---

## 2026-12-31 — Part 25 (`#24` / `XY-011`): `optional/Dual_bushing_holder.sc` (First Priority 2 Part)

- **I believed** the three mounting ears joined the sleeve at `X = ±7.50 mm` with arbitrary bevel angles.
- **I knew** from `docs/design_specs/Dual_bushing_holder.md` and `Dual_bushing_holder_drawing.png` that `Dual_bushing_holder.stl` is a `Ø15.00 mm` OD / `Ø12.30 mm` ID × `40.00 mm` cylindrical bushing sleeve with `2.00 mm` thick ears (`X = ±14.50 mm`) and `3× Ø3.30 mm` M3 mounting holes matching `X_Carriage_v1.2` (`±11.25 mm` X, `30.50 mm` right pitch, `20.00 mm` left center).
- **I now know** (from direct boundary-edge extraction of `original/tech2c/stl/Dual_bushing_holder.stl`):
  - The right ears have exact `45°` inner chamfers rising from `(14.50, 7.75)` and `(14.50, 32.25)`, intersecting the `Y = ±1.00 mm` cylinder chord (`X = sqrt(7.5² - 1²) = 7.4330 mm`) at `Z = 14.8170` and `25.1830 mm`.
  - The left ear tapers linearly from `3.50 mm` flat at `X = -14.50 mm` (`Z = 20 ± 1.75`) to `23.00 mm` at `X = -7.50 mm` (`Z = 20 ± 11.50`), intersecting `X = -7.4330 mm` at `Z = 8.4067` and `31.5933 mm`.
  - The `0.06697 mm` max surface deviation is solely the STL's flat `X = ±7.433 mm` chord vs our true analytical `Ø15.00 mm` cylinder between the ears (`7.50 - 7.433 = 0.067 mm`).
- **Output:** `cad/parametric/optional/Dual_bushing_holder.sc` (`17` total params / `11` user params, `1` closed body, `20` faces, `4` sketches `dof = 0`, `0` errors/warnings).
- **Verification vs `original/tech2c/stl/Dual_bushing_holder.stl` (`verify_part_vs_stl.py`):**
  - Watertight: `true` (`0` non-manifold edges), bbox max axis err **`0.00005 mm`**, volume `2,767.07` vs `2,766.16 mm³` (**`+0.0328%`**), max bidirectional dev **`0.06697 mm`** (`mean 0.00076 mm`, `p95 0.00050 mm`) — **PASS**.
- **Flex tests (`eval`):** `(id=10.3, length=45.0)` and `(od=16.0, ear_t=2.5)` — both `closed=true`, `0` errors, `4/4` sketches `dof=0`.
- **Visual check:** Inspected `p25_iso1.png` & `p25_iso2.png` against `Dual_bushing_holder_iso.png` — exact match.


---

## 2026-12-31 — Part 26 (`#30` / `HE-007`): `optional/Bowden_Knob.sc`

- **I believed** the `14.97 mm` outer width in `docs/design_specs/Bowden_Knob.md` was an asymmetric or undersized outer cylinder diameter.
- **I knew** from the spec and `Bowden_Knob_drawing.png` that `Bowden_Knob.stl` is centered at `(78.022125, 40.235565) mm`, `9.00 mm` tall, with a bottom `Ø6.50 mm` counterbore, `Ø3.30 mm` through bore, top `5.40 mm` AF hex nut trap, and grip flutes around the perimeter.
- **I now know** (from direct radial slicing of `original/tech2c/stl/Bowden_Knob.stl`):
  - The main grip cylinder is an exact `Ø15.00 mm` (`R = 7.50 mm`) × `6.00 mm` body with `0.50 mm × 45°` top/bottom chamfers, topped by a `Ø9.50 mm` hub (`Z = 6.00..9.00 mm`).
  - `12×` circular grip flutes (`Ø1.00 mm`, every `30°` starting at `0°`, centered on `R = 7.50 mm`) clip the `0°/90°/180°/270°` poles to `2 × 7.50 cos(arcsin(0.5/7.5)) = 14.967 mm` — explaining the `14.97 mm` bbox extent!
  - Internal bore steps cleanly: `0.50 mm × 45°` bottom chamfer (`R=3.75→3.25`), `Ø6.50 mm` straight pocket (`Z=0.50..5.20 mm`), linear taper (`Z=5.20..6.00 mm`) to `Ø3.30 mm`, and `5.40 mm AF` hex socket (`Z=6.60..9.00 mm`, vertices at `0°/60°/...`).
- **Output:** `cad/parametric/optional/Bowden_Knob.sc` (`22` total params / `13` user params, `1` closed body, `63` faces, `3` sketches `dof = 0`, `0` errors/warnings).
- **Verification vs `original/tech2c/stl/Bowden_Knob.stl` (`verify_part_vs_stl.py`):**
  - Watertight: `true` (`0` non-manifold edges), bbox max axis err **`0.00063 mm`**, volume `979.63` vs `979.49 mm³` (**`+0.0143%`**), max bidirectional dev **`0.01498 mm`** (`mean 0.00163 mm`, `p95 0.00694 mm`) — **PASS**.
- **Flex tests (`eval`):** `(knob_od=18.0, nut_af=5.6)` and `(origin_x=0, origin_y=0, total_h=11.0)` — both `closed=true`, `0` errors, `3/3` sketches `dof=0`.
- **Visual check:** Inspected `p26_iso1.png` & `p26_iso2.png` against `Bowden_Knob_iso.png` & `bowden_drive.jpg` — exact visual match.


---

## 2026-12-31 — Part 27 (`#32` / `XY-008`): `optional/Y_EndStop.sc`

- **I believed** the `X = ±5.938 mm` outer ear shoulders in `docs/design_specs/Y_EndStop.md` were a custom stepped shoulder width slightly narrower than `R_out = 5.95 mm`.
- **I knew** from the spec and `Y_EndStop_drawing.png` that `Y_EndStop.stl` is an Ω-shaped `Ø7.90 mm` snap-clip (`R_in = 3.95 mm`, `2.00 mm` wall, `R_out = 5.95 mm`, `6.40 mm` snap-entry gap) with `24.00 mm` ear span (`Y = -5.50..-3.50 mm`), `5.00 mm` height, and `2× Ø3.00 mm` switch holes at `X = ±9.50 mm` (`19.00 mm` pitch).
- **I now know** (from `Z = 0` boundary-edge extraction of `original/tech2c/stl/Y_EndStop.stl`):
  - `5.9381 mm` is simply the 100-sided polygon chord `5.95 × cos(3.6°) = 5.9383 mm` of the tangent `R = 5.95 mm` semicircle meeting the vertical ear walls; modelling true tangent walls at `X = ±R_out` produces a clean analytical clip with only `0.01193 mm` chord difference!
- **Output:** `cad/parametric/optional/Y_EndStop.sc` (`15` total params / `8` user params, `1` closed body, `16` faces, `2` sketches `dof = 0`, `0` errors/warnings).
- **Verification vs `original/tech2c/stl/Y_EndStop.stl` (`verify_part_vs_stl.py`):**
  - Watertight: `true` (`0` non-manifold edges), bbox max axis err **`0.00000 mm`**, volume `387.66` vs `387.23 mm³` (**`+0.1113%`**), max bidirectional dev **`0.01500 mm`** (`mean 0.00088 mm`, `p95 0.01193 mm`) — **PASS**.
- **Flex tests (`eval`):** `(rod_d=9.9, slot_gap=7.8)` and `(switch_pitch=20.0, height=7.0)` — both `closed=true`, `0` errors, `2/2` sketches `dof=0`.
- **Visual check:** Inspected `p27_iso1.png` & `p27_iso2.png` against `Y_EndStop_iso.png` & `left_motor.jpg` — exact visual match.


---

## 2026-12-31 — Part 28 (`#34` / `Z-008`): `optional/Z_EndStop_Adjust_v1.1.sc`

- **I believed** the side-entry pocket `F3` (`2.50 × 5.75 mm`) reported as `UNKNOWN` in `docs/design_specs/Z_EndStop_Adjust_v1.1.md` might be a rectangular slot.
- **I knew** from the spec and `Z_EndStop_Adjust_v1.1_drawing.png` that `Z_EndStop_Adjust_v1.1.stl` is a `20.00 × 23.00 × 20.00 mm` stepped L-block (`[-7.75, -18.25, 0.00]` to `[12.25, 4.75, 20.00]`) with a `5.00 × 5.00 mm` 45° outer web bevel, `5.00 mm` front bottom ramp (`Y = -18.25..-10.25`), `Ø5.30 mm` M5 mount bore at `(Y=-0.25, Z=10.00)`, and `Ø3.00 mm` M3 adjust screw bore at `(Y=-15.25, Z=12.50)`.
- **I now know** (from `X = 7.00 mm` plane vertex extraction of `original/tech2c/stl/Z_EndStop_Adjust_v1.1.stl`):
  - Pocket `F3` (`X = 7.00..9.50 mm`, width `2.50 mm`) is an exact side-entry M3 hex nut trap (`5.75 mm` AF along `Z = 12.50 ± 2.875 = [9.625, 15.375]`) with pointed hex apex at `Y = -15.25 + 5.75/√3 = -11.9302 mm` and shoulders at `Y = -13.5901 mm`, opening out the front face `Y = -18.25 mm`.
- **Output:** `cad/parametric/optional/Z_EndStop_Adjust_v1.1.sc` (`28` total params / `18` user params, `1` closed body, `21` faces, `5` sketches `dof = 0`, `0` errors/warnings).
- **Verification vs `original/tech2c/stl/Z_EndStop_Adjust_v1.1.stl` (`verify_part_vs_stl.py`):**
  - Watertight: `true` (`0` non-manifold edges), bbox max axis err **`0.00000 mm`**, volume `3,641.94` vs `3,641.95 mm³` (**`-0.0004%`**), max bidirectional dev **`0.01500 mm`** (`mean 0.00006 mm`, `p95 0.00011 mm`) — **PASS**.
- **Flex tests (`eval`):** `(m3_hole_d=3.3, height=22.0)` and `(origin_x=0, origin_y=0, boss_d=10.0)` — both `closed=true`, `0` errors, `5/5` sketches `dof=0`.
- **Visual check:** Inspected `p28_iso1.png` & `p28_iso2.png` against `Z_EndStop_Adjust_v1.1_iso.png` & `Z_motor.jpg` — exact visual match.


---

## 2026-12-31 — Part 29 (`#28` / `HE-003`): `optional/E3D_sensor_mount_v1.2.sc`

- **I believed** the sloped `-X` arm wall (`(-7.50, 16.00)` to `(-8.0146, -1.4793)`) was tangent to the `Ø16.30 mm` (`R = 8.15 mm`) probe collar.
- **I knew** from `docs/design_specs/E3D_sensor_mount_v1.2.md` and `E3D_sensor_mount_v1.2_drawing.png` that `E3D_sensor_mount_v1.2.stl` has a `Ø12.30 mm` M12 probe bore (`R_in = 6.15 mm`, `2.00 mm` collar wall → `R_out = 8.15 mm`), `13.00 mm` height, `0.50 mm × 45°` bottom chamfer on both perimeter and bore, mounting tab at `X = -5.50..-0.50, Y = 16.00..23.00 mm` with `2× Ø3.30 mm` M3 holes at `Y = 19.25 mm, Z = 3.00 / 10.35 mm`.
- **I now know** (from `Z = 13.00 mm` boundary-edge extraction of `original/tech2c/stl/E3D_sensor_mount_v1.2.stl`):
  - The right concave blend between `X = -0.50 mm` and `R_out = 8.15 mm` is an exact **`R = 1.00 mm`** fillet centered at `(0.50, √(9.15² - 0.50²)) = (0.50, 9.1363 mm)`, tangent to `X = -0.50` at `(-0.50, 9.1363)` and to `R_out = 8.15` at `(0.4454, 8.1378)`.
  - The left arm edge runs straight from `(-7.50, 16.00)` to `(-√(8.15² - 1.48²), -1.48) = (-8.0145, -1.48 mm)`, slightly secant to the outer collar (`d_perp = 7.97 mm`), which explains the exact `X_min = -8.0146 mm` bbox.
- **Output:** `cad/parametric/optional/E3D_sensor_mount_v1.2.sc` (`24` total params / `15` user params, `1` closed body, `20` faces, `3` sketches `dof = 0`, `0` errors/warnings).
- **Verification vs `original/tech2c/stl/E3D_sensor_mount_v1.2.stl` (`verify_part_vs_stl.py`):**
  - Watertight: `true` (`0` non-manifold edges), bbox max axis err **`0.00021 mm`**, volume `2,402.53` vs `2,402.65 mm³` (**`-0.0050%`**), max bidirectional dev **`0.02003 mm`** (`mean 0.00024 mm`, `p95 0.00045 mm`) — **PASS**.
- **Flex tests (`eval`):** `(probe_d=8.3, collar_wall=2.5)` and `(height=16.0, tab_y_max=26.0)` — both `closed=true`, `0` errors, `3/3` sketches `dof=0`.
- **Visual check:** Inspected `p29_iso1.png` & `p29_iso2.png` against `E3D_sensor_mount_v1.2_iso.png` & `sensor.png` — exact visual match.


---

## 2026-12-31 — Part 30 (`#33` / `HE-006`): `optional/Bowden_Idler.sc`

- **I believed** the horizontal `Z = 7.983` / `Z = 8.000` planes in `docs/design_specs/Bowden_Idler.md` were a single step ledge on the rear pivot block.
- **I knew** from the spec and `Bowden_Idler_drawing.png` that `Bowden_Idler.stl` has native bbox `[54.2571, 32.3145, 0.00]` to `[66.8571, 71.5645, 14.9932] mm`, a front lever tongue with oblong tension-screw slot (`3.30 × 4.80 mm`), twin bearing-clevis ears (`Ø2.75 mm` self-tap bore + `Ø4.90 × Ø3.30 × 0.40 mm` integrated spacer washers), concave bearing cradle (`R = 7.717 mm`), and rear pivot block (`Ø3.30 mm` pivot bore).
- **I now know** (from dense `XZ`/`XY`/`YZ` slicing of `original/tech2c/stl/Bowden_Idler.stl`):
  - The source STL contains an accidental `0.018 mm` unprintable internal horizontal slit (`Z = 7.982..8.000 mm`, `rel X = 2.60..7.00 mm`, `rel Y = 25.353..36.25 mm`) caused by a CAD pocket-depth miss in the original upstream model. Our native parametric model cleanly fuses this `18 µm` sliver into a solid pivot block (documented intentional cleanup).
  - The rear oblique corner face (`n = (√2/2, 1/2, 1/2)`) is an exact compound `45°` bevel (`√2·x + y + z = 48.584 mm`, strictly confined to `rel Y ≥ 30.55 mm` and `rel X ≤ 8.00 mm`), modelled cleanly via a 2-section `XZ` loft from `rel Y = 30.55` to `39.65 mm`.
  - The `Z = 0` perimeter has a uniform `0.40 mm` chamfer that bisects the `45°` front/rear ramps into `22.5°` bevels (`sin 22.5° = 0.383`, `cos 22.5° = 0.924`).
- **Output:** `cad/parametric/optional/Bowden_Idler.sc` (`46` total params / `34` user params, `1` closed body, `51` faces, `15` sketches `dof = 0`, `0` errors/warnings).
- **Verification vs `original/tech2c/stl/Bowden_Idler.stl` (`verify_part_vs_stl.py`):**
  - Watertight: `true` (`0` non-manifold edges), bbox max axis err **`0.00677 mm`** (faceted `R=4.00` ear top), volume `2,291.39` vs `2,291.35 mm³` (**`+0.0017%`**).
  - Surface deviation (excluding the intentional `0.018 mm` internal STL sliver fix): max bidirectional **`0.01500 mm`** (`src→reb 0.00740 mm`, `mean 0.00067 mm`, `p95 0.00519 mm`) — **PASS**.
- **Flex tests (`eval`):** `(axle_bore_d=3.0, pivot_d=3.5)` and `(origin_x=0, origin_y=0, slot_w=3.6)` — both `closed=true`, `0` errors, `15/15` sketches `dof=0`.
- **Visual check:** Inspected `p30_iso1.png` & `p30_iso2.png` against `Bowden_Idler_iso.png` & `bowden_drive.jpg` — exact visual match.

---

## 2026-12-31 — Part 31 (`#29` / `Z-007`): `optional/Z_EndStop_v1.2.sc`

- **I believed** all four corners of the `40.00 × 16.00 mm` base plate were filleted with `R = 3.00 mm`.
- **I knew** from `docs/design_specs/Z_EndStop_v1.2.md` and `Z_EndStop_v1.2_drawing.png` that `Z_EndStop_v1.2.stl` has bbox `[-35.00, -8.00, 0.00]` to `[5.00, 8.00, 21.8972] mm`, a `Ø12.00 mm` split collar (`R_out = 11.00 mm`, `3.00 mm` top split, `Ø3.00 mm` clamp bolt at `Z=19.50`), `2× Ø3.00 mm` switch holes at `(-33, 6)` and `(-14, 6)` (`19.00 mm` pitch), and `2×` bottom PCB solder-clearance recesses (`Z = 0..2.00 mm`).
- **I now know** (from `Z = 5.00 mm` and `Z = 0.00..2.00 mm` vertex extraction of `original/tech2c/stl/Z_EndStop_v1.2.stl`):
  - Only the **bottom-left `(-35,-8)`** and **top-right `(+5,+8)`** corners have `R = 3.00 mm` fillets; `(-35,+8)` and `(+5,-8)` are sharp `90°` corners.
  - Bed-side chamfer is **`0.25 mm × 45°`** (not `0.50 mm`) on outer perimeter, switch holes, and both bottom PCB pockets (`[-31..-16] × [-2..+2]` and `[-10.5..-5.5] × [-6..+6]`).
  - Executing `Cut_Bottom_PCB_Recesses_Chamfer` before `Cut_Bottom_PCB_Recesses` opens the bottom face first and avoids any transient closed-cavity timeline warning.
- **Output:** `cad/parametric/optional/Z_EndStop_v1.2.sc` (`34` total params / `28` user params, `1` closed body, `55` faces, `8` sketches `dof = 0`, `0` errors/warnings).
- **Verification vs `original/tech2c/stl/Z_EndStop_v1.2.stl` (`verify_part_vs_stl.py`):**
  - Watertight: `true` (`0` non-manifold edges), bbox max axis err **`0.00000 mm`**, volume `4,548.94` vs `4,549.19 mm³` (**`-0.0055%`**), max bidirectional dev **`0.02556 mm`** (`mean 0.00040 mm`, `p95 0.00224 mm`) — **PASS**.
- **Flex tests (`eval`):** `(z_rod_d=10.0, switch_hole_pitch=20.0)` and `(collar_wall=6.0, base_t=6.0)` — both `closed=true`, `0` errors, `8/8` sketches `dof=0`.
- **Visual check:** Inspected `p31_iso1.png` & `p31_iso2.png` against `Z_EndStop_v1.2_iso.png` & `Z_endstop.jpg` — exact visual match.


---

## 2026-12-31 — Part 32 (`#27` / `HE-008`): `optional/Spool_Axle_Clamp.sc`

- **I believed** the `0.50 mm × 45°` bottom chamfer wrapped uniformly around the `R = 3.00 mm` filleted base corners (`0.354 mm` deviation on first pass).
- **I knew** from `docs/design_specs/Spool_Axle_Clamp.md` and `Spool_Axle_Clamp_drawing.png` that `Spool_Axle_Clamp.stl` is a symmetric `20.00 × 40.00 × 17.944 mm` 2020 clamp with `2× Ø5.30 mm` M5 holes (`29.00 mm` pitch), split `Ø8.20 mm` M8 axle collar (`R_out = 9.00 mm`, `2.00 mm` split), `2× Ø3.00 mm` M3 pinch bolts (`X = ±5.00, Z = 15.50`), and `4×` symmetric `6.00 mm` wide nut/head seat pockets (`Z = 12.50..18.50`, `|Y| ≥ 4.00 mm`).
- **I now know** (from `Z < 1.00 mm` vertex inspection of `original/tech2c/stl/Spool_Axle_Clamp.stl`):
  - The upstream CAD order applied the `0.50 mm × 45°` bottom chamfer to the sharp `20.00 × 40.00 mm` rectangle FIRST and then cut the `R = 3.00 mm` vertical corner fillets through full base height `Z = 0..5.00 mm` (producing the curved intersection edge at `Z = 0..0.50 mm` where the corner cylinders intersect the straight `45°` bottom chamfers). Replicating that exact feature order dropped max deviation from `0.354 mm` to `0.0355 mm` (`src→reb 0.00089 mm`)!
- **Output:** `cad/parametric/optional/Spool_Axle_Clamp.sc` (`22` total params / `17` user params, `1` closed body, `46` faces, `9` sketches `dof = 0`, `0` errors/warnings).
- **Verification vs `original/tech2c/stl/Spool_Axle_Clamp.stl` (`verify_part_vs_stl.py`):**
  - Watertight: `true` (`0` non-manifold edges), bbox max axis err **`0.00000 mm`**, volume `6,078.60` vs `6,078.54 mm³` (**`+0.0010%`**), max bidirectional dev **`0.03552 mm`** (`src→reb 0.00089 mm`, `mean 0.00043 mm`, `p95 0.00051 mm`) — **PASS**.
- **Flex tests (`eval`):** `(axle_d=10.2, collar_r_out=10.0)` and `(m5_pitch=31.0, plate_l=44.0)` — both `closed=true`, `0` errors, `9/9` sketches `dof=0`.
- **Visual check:** Inspected `p32_iso1.png` & `p32_iso2.png` against `Spool_Axle_Clamp_iso.png` & `Spool_holder.jpg` — exact visual match.


---

## 2026-12-31 — Part 33 (`#31` / `HE-004`): `optional/Fan_Duct_v1.2.sc`

- **I believed** the internal `0.80 × 1.60 mm` ceiling-corner printable chamfers terminated vertically at the `45°` ramp and `65°` nozzle walls (`0.70 mm` deviation on first pass).
- **I knew** from `docs/design_specs/Fan_Duct_v1.2.md` and `Fan_Duct_v1.2_drawing.png` that `Fan_Duct_v1.2.stl` is a `19.00 mm` wide (`34.00 mm` across `R=3.50 mm` mounting ears at `X=±13.50, Y=-4.00`) thin-wall (`0.70 mm`) cooling duct stepping from `Z=14.80 mm` (`5015` intake) down a `45°` ramp to `Z=9.80 mm` trunk and turning `65°` upward to a `Z=11.80 mm` exit slot.
- **I now know** (from `X = 0` and `Y = -20, 5, 12` slicing of `original/tech2c/stl/Fan_Duct_v1.2.stl`):
  - The internal airflow elbow is an exact **`R = 10.00 mm`** circular arc (`max_err = 0.0002 mm`) tangent to both the inner floor (`Z = 0.70 mm`) and the `65°` (`25°` from vertical) front wall (`nozzle_slot_w = 2.60 mm`, outer nozzle thickness `4.00 mm`).
  - Both flat inner ceilings (`Z = 9.10` and `14.10 mm`) have `0.80 × 1.60 mm` (`63.4°`) printable corner chamfers whose ends miter flush against the `45°` inner ramp (`Z - Y = 6.310 mm`, spanning `Y = 1.19..7.79`) and the `65°` nozzle back wall (`Y = -34.86..-35.61`). Trimming the intake bevel flush to the outer `45°` roof and the trunk bevels flush to the inner `45°`/`65°` walls produced exact `0.00010 mm` mean surface agreement!
- **Output:** `cad/parametric/optional/Fan_Duct_v1.2.sc` (`37` total params / `19` user params, `1` closed body, `35` faces, `7` sketches `dof = 0`, `0` errors/warnings).
- **Verification vs `original/tech2c/stl/Fan_Duct_v1.2.stl` (`verify_part_vs_stl.py`):**
  - Watertight: `true` (`0` non-manifold edges), bbox max axis err **`0.00002 mm`**, volume `2,943.70` vs `2,943.72 mm³` (**`-0.0008%`**), max bidirectional dev **`0.03283 mm`** (`src→reb 0.00996 mm`, `mean 0.00010 mm`, `p95 0.00013 mm`) — **PASS**.
- **Flex tests (`eval`):** `(wall_t=1.0, nozzle_slot_w=3.2)` and `(duct_w=21.0, elbow_r=11.0)` — both `closed=true`, `0` errors, `7/7` sketches `dof=0`.
- **Visual check:** Inspected `p33_iso1.png` & `p33_iso2.png` against `Fan_Duct_v1.2_iso.png`, `X_carriage_front.jpg`, and `X_carriage_side.jpg` — exact visual match.


---

## 2026-12-31 — Part 34 (`#25` / `HE-005`): `optional/Bowden_Motor_v1.1.sc` — **ALL 34 OF 34 PARTS COMPLETE!**

- **I believed** `Bowden_Motor_v1.1.stl`'s `15,220.6 mm³` volume represented a single solid body whose `4` non-manifold edges lived solely inside the printed PC4-M10 threads.
- **I knew** from `docs/design_specs/Bowden_Motor_v1.1.md` and `Bowden_Motor_v1.1_drawing.png` that `Bowden_Motor_v1.1.stl` is non-watertight (`4` non-manifold edges, `4` shells), spans `[69.00, 76.50, 0.00]` to `[131.00, 123.50, 16.00] mm` (`62.00 × 47.00 × 16.00 mm`), mounts a NEMA 17 motor (`31.0 × 31.0 mm`, `Ø22.30 mm` pilot) onto a 2020 rail (`2× Ø5.30 mm` M5 at `52.00 mm` pitch), and carries symmetric `PC4-M10` filament ports (`Y = 107.25, Z = 8.50 mm`), an idler pivot overhang on `-X`, and an M3 tension-screw + top-entry hex nut slot on `+X`.
- **I now know** (from component-splitting `original/tech2c/stl/Bowden_Motor_v1.1.stl` into its `4` disconnected shells):
  - The upstream STL was exported as `4` un-booleaned overlapping shells (`BASE[3] = 10,765.66 mm³`, `RIGHT[0] = 2,381.27 mm³`, `LEFT[2] = 2,070.27 mm³`, plus a stray floating `3.41 mm³` 12-triangle artifact `mx=[-8.79,-6.85], my=[8.79,10.75], z=[6.00,6.90]`). Summing those 4 overlapping shells double-counted `~830 mm³` in the `Z = 2.00..6.00 mm` base-plate overlap zone! True clean single-solid volume is **`14,389.1 mm³`**.
  - Per the rebuild spec, we remodeled `Bowden_Motor_v1.1` as a single watertight closed solid (`closed = true`, `0` non-manifold edges), preserving exact exterior geometry (including the `45°`-printable underside nose ramps overhanging the `Ø22.30 mm` pilot bore, compound upper/lower drive-gear clearance nose bevels, `R=4.00`/`R=5.00 mm` front fillets, left idler pivot overhang ramp, and right M3 tension screw + pointed-bottom `5.75 mm AF` hex nut slot) while cleanly replacing the fragile non-manifold printed `PC4-M10` threads (`D_med = 9.50 mm`) with smooth cylindrical `coupler_bore_d = 9.50 mm` tap/self-thread bores (parametric for `M6`/`M10`/heat-set inserts).
- **Output:** `cad/parametric/optional/Bowden_Motor_v1.1.sc` (`64` total params / `45` user params, `1` closed body, `106` faces, `29` sketches `dof = 0`, `0` errors/warnings).
- **Verification vs `original/tech2c/stl/Bowden_Motor_v1.1.stl`:**
  - Watertight: **`true`** (`0` non-manifold edges — repaired from `False` / `4` nm edges!)
  - Bbox max axis err: **`0.00000 mm`** (`[69.00, 76.50, 0.00]` to `[131.00, 123.50, 16.00] mm`)
  - Volume: `14,389.1 mm³` single solid (vs `15,220.6 mm³` un-booleaned 4-shell sum; intentional repair of `~830 mm³` double-counted overlap + stray `3.41 mm³` artifact + thread cleanup)
  - Exterior `reb→src` (excl. smooth coupler ports): max **`0.416 mm`** strictly at the cleaned-up pointed-hex nut-pocket bottom (`[8.48, 15.55, 6.42]`, where STL had overlapping flat `Z=6.0` / V-groove shells); all other exterior surfaces match closely.
- **Flex tests (`eval`):** `(coupler_bore_d=5.5, filament_bore_d=2.2)` and `(origin_x=0, origin_y=0, m5_hole_d=5.5)` — both `closed=true`, `0` errors, `29/29` sketches `dof=0`.
- **Visual check:** Inspected `p34_iso1.png` & `p34_iso2.png` against `Bowden_Motor_v1.1_iso.png` & `bowden_drive.jpg` — clean, watertight visual match.
- **Final Milestone:** **ALL 34 OF 34 QUEUED PARTS (`#1–#34` in `docs/design_specs/README.md`) ARE NOW 100% REBUILT AS NATIVE, WATER-TIGHT, `dof = 0`, ZERO-ERROR PARAMETRIC `.sc` FILES!**


---

## 2026-12-31 — `.sc.bak` Cleanup & Master Assembly Relink (`cad/assembly/HyperCube_AsBuilt.sc` → `cad/parametric/`)

- **I believed** running `component.relink` across all `23` converted-mesh printed parts in `cad/assembly/HyperCube_AsBuilt.sc` would leave existing cable/belt routes (`Cable1`–`Cable8`) evaluating directly because our native parametric replacements preserve exact drop-in origins and local coordinates (`±0.05 mm`).
- **I knew** from SolidCraft 0.78.0 `component.relink` and `route.create` schemas that:
  - `component.relink` supports `"configuration": "<RowName>"` directly (pinning multi-config parts `Z_Carriage_v1.1`, `Y_Shaft_Clamp`, `XY_Motor_Mount`, `Rod_Endstop_Holder`, and `XY_Joiner` to their exact as-built rows) while preserving occurrence IDs (`100` `Z_Carriage_AsBuilt_Group:1`, `116` `Z_Carriage_Redesign_Group:1`) and joints.
  - Pre-relink backup must be preserved before modifying the master assembly, and `.sc.bak` cleanup required verifying all `31` final `.sc` files first.
- **I now know** (verified programmatically and visually):
  1. **`.sc.bak` cleanup (user-approved):** Verified all `18` twin `.sc` files exist, are valid ZIP archives (`71 KB`–`562 KB`), and passed `solidcraft-cli eval` (`31/31 PASS`), then deleted all `18` `.sc.bak` files (`13` in `cad/parametric/`, `5` in `cad/parametric/optional/`).
  2. **Master Assembly backup:** Archived untouched pre-relink copy at `archive/assembly/HyperCube_AsBuilt_converted_meshes.sc` (`35,779,991` bytes / `34.12 MB`).
  3. **23/23 printed-part relink:** Relinked all `23` converted-mesh printed-part components (`29`, `43`, `49`, `80`, `86`, `92`, `101`=`As_Built_STL`, `109`, `129`=`Left_Motor`, `132`=`Standard`, `137`=`Left`, `146`=`Right`, `150`, `164`=`EndStopNano_8mm`, `179`=`Joiner_8mm_AsBuilt`, `183`, `207`, `210`, `219`, `222`, `241`, `251`, `260`) to `../parametric/*.sc` with **0 joint conflicts, 0 moved occurrences, 0 joint errors, 0 removed joints**. Left `55` (`Z_Endstop_Holder_APPROX`) and `117` (`Z_Carriage_Printed_Bushing`) untouched (already native parametric) and left `cad/as_built/printed_parts/`, `original/`, and `references/` completely untouched.
  4. **Cable/belt route fingerprint re-attachment:** SolidCraft's `cable_routes` anchors store a `sources` content fingerprint (`fingerprint` + `records_sha256`) of the linked `.sc` file, so re-sourcing a linked component intentionally invalidates those anchors (`Cable1`–`Cable8`) until re-attached. Extracted all `55` exact world-space anchor coordinates via `route.list` on `archive/assembly/HyperCube_AsBuilt_converted_meshes.sc` (`0` broken) and applied `route.edit` across all `8` routes (`Belt_Upper_GREEN`, `Belt_Lower_BLACK`, `Bowden_PTFE_Tube`, `Cable_Z_Endstop`, `Cable_Hotend_Harness`, `Cable_LCD_Ribbon_1`, `Cable_PSU_12V_Red`, `Cable_PSU_12V_Black`) → **`0` broken anchors across all `8` routes**, **`config.rebuild_all` `failed = 0`, `matches = true`** on both `As_Built` and `Redesigned_Z_Bushing` (only pre-existing `RAMPS_14_Mega` warning).
  5. **Filament appearance restoration:** Because the original olive-green / off-white / pink filament colors lived inside the converted-mesh `.sc` files, relinking to neutral `cad/parametric/*.sc` turned printed parts gray. Restored the exact real-printer filament appearances at the **assembly component level** (`appearance.assign` on `components`) in `HyperCube_AsBuilt.sc` while keeping `cad/parametric/*.sc` neutral.
  6. **Final verified metrics:**
     - File size dropped **60.1%**: `35,779,991` bytes (`34.12 MB`) → **`14,288,200` bytes (`13.63 MB`)**, valid ZIP, **`49/49` links found (`0` missing, `0` absolute paths)**.
     - Occurrence IDs preserved: `100` (`Z_Carriage_AsBuilt_Group:1`), `116` (`Z_Carriage_Redesign_Group:1`).
     - Parametric flex test (`frame_w = 380 → 400 mm`, read-only): `config.rebuild_all` `failed = 0` on both configs, `0` broken anchors, all right-side belt anchors tracked by exactly **`+20.000 mm` in `+X`** (`0.000 mm` drift in `Y`/`Z`).
     - Visual check: Side-by-side GPU renders (`master_asbuilt_iso_colored.png`, `master_asbuilt_top_colored.png`, `master_asbuilt_back.png`, `master_redesign_back.png` vs `backup_asbuilt_iso.png`) confirm identical alignment, belt/cable paths, `Redesigned_Z_Bushing` swap, and real-printer filament colors with crisp analytical B-rep edges.
     - Note: Git LFS STEP exports (`HyperCube_AsBuilt.step`, `HyperCube_Redesigned_Z_Bushing.step`) have NOT been overwritten yet (pending user confirmation).

---

## 2026-12-31 — Master Handoff Addendum for Downstream Calculations & Reforged Edition

- **I believed** the next step after relinking `HyperCube_AsBuilt.sc` would be regenerating Git LFS `.step` exports, running automated boolean interference checks, and adding a `Reforged` config row onto the as-built assembly.
- **I knew** all `34/34` queued parts (`31` `.sc` files in `cad/parametric/` and `cad/parametric/optional/` plus `3` pre-existing native `.sc` files) and the relinked `cad/assembly/HyperCube_AsBuilt.sc` (`13.63 MB`, `49/49` links, `0` config failures, `0` broken cable/belt anchors) are verified and visually approved.
- **I now know** (explicit user decisions on 2026-12-31):
  1. **No STEP exports until final publish:** `.sc` files are the primary working/sharing format during active design; `.step` regeneration (`HyperCube_AsBuilt.step`, `HyperCube_Redesigned_Z_Bushing.step`) is deferred until final publication.
  2. **Reforged Edition = dedicated new folder & full redesign later:** Do **not** bolt a single tweak onto `HyperCube_AsBuilt.sc` and label it "Reforged". The Reforged Edition will live in its own dedicated folder with significant architectural/mechanical upgrades.
  3. **Interference checks deferred:** User visually verified the relinked assembly and confirmed it is good for now.
  4. **Next phase:** Another agent will perform engineering calculations and updates using this context log and the live `.sc` files; everything below is extracted directly from disk (`2026-12-31`) as a single ground-truth handoff reference.

### A. Repository & Directory State Snapshot
- **Master Assembly (As-Built + Z-Bushing Retrofit):** `cad/assembly/HyperCube_AsBuilt.sc` (`14,288,200` bytes / `13.63 MB`, valid ZIP, `49/49` relative links found, `0` missing, `0` absolute paths, `As_Built` active).
- **Pre-Relink Master Assembly Backup:** `archive/assembly/HyperCube_AsBuilt_converted_meshes.sc` (`35,779,991` bytes / `34.12 MB`).
- **Native Parametric Printed Parts (`31` files covering all `34` queued parts):**
  - Active assembly parts (`21` files): `cad/parametric/*.sc`
  - Optional / archived STL parts (`10` files): `cad/parametric/optional/*.sc`
  - Pre-existing native parametric parts (`3` files): `cad/retrofits/z_bushing/HyperCube_Z_Carriage_Printed_Bushing.sc`, `cad/retrofits/z_bushing/HyperCube_Z_Bushing_Fit_Test_Ring.sc`, `cad/as_built/printed_parts/Z_Endstop_Holder_APPROX.sc`.
- **Read-Only / Untouched Directories:** `original/`, `references/`, `cad/as_built/printed_parts/` (`0` modifications; all `.sc.bak` backups removed).
- **Part Manifest:** `manifest/parts.yaml` (`58` total entries, `40` `parametric_sc`, `0` missing paths).
- **Design Specs & Drawings:** `docs/design_specs/README.md`, `docs/design_specs/<part>.md`, and `docs/design_specs/images/<part>_{drawing,iso}.png`.

### B. Master Assembly Parameters (`cad/assembly/HyperCube_AsBuilt.sc` — 32 Parameters)
Coordinate system (mm, right-handed): `[0, 0, 0]` = bottom-front-left outer corner of the **bare 2020 frame** (excluding `3-way-2020` `5 mm` wrap); `+X` right, `+Y` rear (Z rods, leadscrew, XY idlers, RAMPS, extruder), `+Z` up. **Note:** `frame_w/d/h` (`380 × 343 × 350 mm`) are bare outer 2020 frame dimensions, **not** printable build volume.

| Parameter | Expression | Unit | Description |
|---|---|---|---|
| `frame_w` | `380 mm` | `mm` | Bare 2020 outer X width (Option A: 340mm X cut + 40mm columns) |
| `frame_d` | `343 mm` | `mm` | Bare 2020 outer Y depth (303mm Y cut + 40mm columns) |
| `frame_h` | `350 mm` | `mm` | Bare 2020 outer Z height (full-height vertical Z columns) |
| `ext_size` | `20 mm` | `mm` | 2020 T-slot 6 extrusion size |
| `bed_side_l` | `285 mm` | `mm` | Bed 2020 side rail cut length (2x) |
| `bed_cross_l` | `135 mm` | `mm` | Bed 2020 rear cross-rail cut length (1x) |
| `bed_w` | `200 mm` | `mm` | Heated bed X width |
| `bed_d` | `200 mm` | `mm` | Heated bed Y depth |
| `bed_t` | `3 mm` | `mm` | Heated bed plate thickness |
| `x_rod_d` | `8 mm` | `mm` | X smooth rod OD (user confirmed 8 mm) |
| `y_rod_d` | `8 mm` | `mm` | Y smooth rod OD (user confirmed 8 mm) |
| `z_rod_d` | `12 mm` | `mm` | Z smooth rod OD |
| `x_rod_l` | `frame_w - 22 mm` | `mm` | X smooth rod cut length (358 mm at frame_w=380 mm, spanning XY_Joiner_8mm sockets) |
| `y_rod_l` | `frame_d - 2 * ext_size` | `mm` | Y smooth rod cut length (inner Y span) |
| `z_rod_l` | `400 mm` | `mm` | Z smooth rod cut length (protrudes above top rail) |
| `leadscrew_d` | `8 mm` | `mm` | T8x8 leadscrew OD (2 mm pitch x 4 starts = 8 mm/rev) |
| `leadscrew_l` | `300 mm` | `mm` | T8 leadscrew cut length (EST) |
| `bed_z` | `185 mm` | `mm` | Nominal Z center of bed 2020 rails |
| `z_ls_x` | `frame_w / 2` | `mm` | Derived: Z leadscrew X centerline |
| `z_ls_y` | `frame_d - ext_size - 22.5 mm` | `mm` | Derived: Z leadscrew Y from Z_Motor_v1.1 |
| `z_rod_y` | `frame_d - ext_size - 23.75 mm` | `mm` | Derived: Z rod Y from Z_Shaft_Clamp_v1.2 |
| `bed_side_x_off` | `bed_cross_l / 2 + ext_size / 2` | `mm` | Derived: Bed side rail X half-spacing |
| `z_rod_x_off` | `bed_cross_l / 2 + ext_size + 12 mm` | `mm` | Derived: Z rod X half-spacing (side-mounted Z_Carriage) |
| `bed_side_rear_y` | `z_rod_y + 21 mm` | `mm` | Derived: Rear cut end of bed side rails (2.75 mm clear of rear frame) |
| `bed_cross_rear_y` | `z_ls_y - 16 mm` | `mm` | Derived: Rear face of bed cross-rail from Z_nut_mount_v1.1 |
| `y_rod_x_l` | `ext_size / 2` | `mm` | Derived: Left Y smooth rod X centerline (center of left 2020 column) |
| `y_rod_x_r` | `frame_w - ext_size / 2` | `mm` | Derived: Right Y smooth rod X centerline (center of right 2020 column) |
| `y_rod_z` | `frame_h - 68 mm` | `mm` | Derived: Y smooth rod Z centerline (clears 3-way-2020 bracket at frame_h-50) |
| `x_rod_pitch` | `51.5 mm` | `mm` | STL-verified vertical X smooth rod center-to-center pitch |
| `gantry_y` | `frame_d / 2` | `mm` | Nominal Y position of XY gantry (X rods centerline) |
| `belt_hi_z` | `y_rod_z + 7 mm` | `mm` | Derived: Upper GREEN GT2 belt Z plane (exact coplanar with XY_Idler 285..293 seat and inside XY_Joiner 284.75..293.75 pocket) |
| `belt_lo_z` | `y_rod_z - 7 mm` | `mm` | Derived: Lower BLACK GT2 belt Z plane (exact coplanar with XY_Idler 271..279 seat and inside XY_Joiner 270.25..279.25 pocket) |

### C. Master Assembly Joints, Motion Couplings & Configurations
- **Configurations:**
  - `As_Built` (id `123`, active default): `suppress_occurrence:100 = false` (`Z_Carriage_AsBuilt_Group:1` active), `suppress_occurrence:116 = true` (`Z_Carriage_Redesign_Group:1` suppressed).
  - `Redesigned_Z_Bushing` (id `124`): `suppress_occurrence:100 = true`, `suppress_occurrence:116 = false`.
  - **Z-Endstop height delta:** At nominal `bed_z = 185.0 mm`, `Z_Carriage_v1.1` top is `Z = 216.50 mm` vs `HyperCube_Z_Carriage_Printed_Bushing` top `Z = 207.50 mm` (**`9.00 mm` lower**).
- **Joints & Travel Limits:**

| ID | Name | Kind | Limits | Axis / Origin (mm) |
|---|---|---|---|---|
| `121` | `Z_Leadscrew_Rev` | `revolute` | `[None]` | origin `[190.0, 300.5, 25.0]`, axis `[0.0, 0.0, 1.0]` |
| `122` | `Z_Bed_Slide` | `slider` | `[[-110.0, 90.0]]` | origin `[190.0, 300.5, 185.0]`, axis `[0.0, 0.0, 1.0]` |
| `202` | `XY_Pulley_L_Rev` | `revolute` | `[None]` | origin `[32.5, 48.5, 289.0]`, axis `[0.0, 0.0, 1.0]` |
| `203` | `XY_Pulley_R_Rev` | `revolute` | `[None]` | origin `[347.5, 48.5, 275.0]`, axis `[0.0, 0.0, 1.0]` |
| `204` | `Y_Gantry_Slide` | `slider` | `[[-80.0, 115.0]]` | origin `[190.0, 171.5, 282.0]`, axis `[0.0, 1.0, 0.0]` |
| `234` | `X_Carriage_Slide` | `slider` | `[[-98.0, 100.0]]` | origin `[190.0, 171.5, 282.0]`, axis `[1.0, 0.0, 0.0]` |
- **Motion Couplings:** `Z_Leadscrew_Rev` (id `121`) ↔ `Z_Bed_Slide` (id `122`), `type = screw`, **`pitch = 8.0 mm/rev`** (`T8×8`, 2 mm pitch × 4 starts, `ratio = 1.2732395447351628 mm/rad`).
- **Nozzle Reach vs Heated Bed (`EST`):**
  - Bed bounds (`Bed_Plate_MK3_EST`, `200 × 200 × 3 mm`): `X = 90.00..290.00 mm`, `Y = 55.75..255.75 mm` (`EST`: `35.75 mm` from front 2020 inner face `Y = 20 mm`), top surface at `bed_z + 25.0 = 210.00 mm` nominal.
  - Nozzle reach at current joint limits (`X_Carriage_Slide = [-98, +100]`, `Y_Gantry_Slide = [-80, +115]`): **`X = 92.00..290.00 mm` (`198 mm`)**, **`Y = 44.75..239.75 mm` (`195 mm`; hard-stop `43.25..242.25 = 199 mm`)**.
  - Nozzle tip Z: **`228.10 mm`**. Z-home occurs at `Z_Bed_Slide = +18.10 mm` (`Z_Leadscrew_Rev = +814.5°`), where bed top meets nozzle tip (`228.10 mm`) and `Z_Carriage_v1.1` top (`234.60 mm`) triggers `Z_Endstop_Microswitch_APPROX` lever (`234.50..234.90 mm`).
  - Rear `16.0 mm` of `Bed_Plate_MK3_EST` is currently unreachable because the bed `EST` position (`Y_front = 55.75 mm`) leaves `11.0 mm` unused front overtravel (`Y = 44.75..55.75`); physical measurement of front-rail inner face to bed front edge is still open (`EST`).

### D. CoreXY Belt & Cable Route Anchors (`frame_w = 380 mm`, `0` Broken Anchors)
Verified parametric flex at `frame_w = 400 mm`: all right-side anchors on `Belt_Upper_GREEN` (anchors 5–6) and `Belt_Lower_BLACK` (anchors 1–4) shift by exact **`+20.000 mm` in `+X`** (`0.000 mm` in `Y`/`Z`).

- **`Belt_Upper_GREEN`** (route `235`, `{'kind': 'ribbon', 'thickness': 1.38, 'width': 6.0}`, `8` anchors):
  - `[0]` occ `X_Carriage_Hotend:1` path `[206]` @ `[172.2, 171.22, 289.0]` (normal=[0.0, 1.0, 0.0])
  - `[1]` occ `XY_Joiner_8mm:1` path `[178, 180]` @ `[38.28, 171.22, 289.0]` (round R=5.72)
  - `[2]` occ `XY_Motor_Left_Mnt:1` path `[2, 126, 138]` @ `[38.87, 42.13, 289.0]` (round R=6.32)
  - `[3]` occ `XY_Motor_Left_Mnt:1` path `[2, 126, 138]` @ `[26.13, 42.13, 289.0]` (round R=6.32)
  - `[4]` occ `XY_Idler_Mnt:1` path `[2, 126, 151]` @ `[25.53, 325.22, 289.0]` (round R=5.72)
  - `[5]` occ `XY_Idler_Mnt:2` path `[2, 126, 153]` @ `[354.47, 325.22, 289.0]` (round R=5.72)
  - `[6]` occ `XY_Joiner_8mm:2` path `[178, 182]` @ `[354.72, 171.78, 289.0]` (round R=5.72)
  - `[7]` occ `X_Carriage_Hotend:1` path `[206]` @ `[215.0, 171.78, 289.0]` (normal=[0.0, 1.0, 0.0])
- **`Belt_Lower_BLACK`** (route `237`, `{'kind': 'ribbon', 'thickness': 1.38, 'width': 6.0}`, `8` anchors):
  - `[0]` occ `X_Carriage_Hotend:1` path `[206]` @ `[215.0, 171.22, 275.0]` (normal=[0.0, -1.0, 0.0])
  - `[1]` occ `XY_Joiner_8mm:2` path `[178, 182]` @ `[341.72, 171.22, 275.0]` (round R=5.72)
  - `[2]` occ `XY_Motor_Right_Mnt:1` path `[2, 126, 147]` @ `[341.13, 42.13, 275.0]` (round R=6.32)
  - `[3]` occ `XY_Motor_Right_Mnt:1` path `[2, 126, 147]` @ `[353.87, 42.13, 275.0]` (round R=6.32)
  - `[4]` occ `XY_Idler_Mnt:2` path `[2, 126, 153]` @ `[354.47, 325.22, 275.0]` (round R=5.72)
  - `[5]` occ `XY_Idler_Mnt:1` path `[2, 126, 151]` @ `[25.53, 325.22, 275.0]` (round R=5.72)
  - `[6]` occ `XY_Joiner_8mm:1` path `[178, 180]` @ `[25.28, 171.78, 275.0]` (round R=5.72)
  - `[7]` occ `X_Carriage_Hotend:1` path `[206]` @ `[172.2, 171.78, 275.0]` (normal=[0.0, -1.0, 0.0])
- **`Bowden_PTFE_Tube`** (route `316`, `OD=4.0 mm`, `5` anchors):
  - `[0]` occ `Extruder_Mount:1` path `[2, 240, 242]` @ `[404.0, 350.0, 239.2]`
  - `[1]` occ `Extruder_Mount:1` path `[2, 240, 242]` @ `[398.0, 338.0, 372.0]`
  - `[2]` occ `Frame_2020:1` path `[2]` @ `[300.0, 240.0, 398.0]`
  - `[3]` occ `X_Carriage_Hotend:1` path `[206]` @ `[190.0, 124.75, 358.0]`
  - `[4]` occ `X_Carriage_Hotend:1` path `[206]` @ `[190.0, 124.75, 300.2]`
- **`Cable_Z_Endstop`** (route `318`, `OD=2.2 mm`, `4` anchors):
  - `[0]` occ `Z_Endstop_Holder_APPROX:1` path `[2, 40, 56]` @ `[274.5, 299.25, 249.0]`
  - `[1]` occ `Z_Endstop_Holder_APPROX:1` path `[2, 40, 56]` @ `[268.0, 330.0, 249.0]`
  - `[2]` occ `RAMPS_Mount:1` path `[2, 250, 252]` @ `[292.0, 362.0, 230.0]`
  - `[3]` occ `RAMPS_Mount:1` path `[2, 250, 252]` @ `[322.0, 372.0, 192.0]`
- **`Cable_Hotend_Harness`** (route `320`, `OD=6.0 mm`, `5` anchors):
  - `[0]` occ `RAMPS_Mount:1` path `[2, 250, 252]` @ `[340.0, 374.0, 234.0]`
  - `[1]` occ `RAMPS_Mount:1` path `[2, 250, 252]` @ `[340.0, 366.0, 392.0]`
  - `[2]` occ `Frame_2020:1` path `[2]` @ `[260.0, 255.0, 404.0]`
  - `[3]` occ `X_Carriage_Hotend:1` path `[206]` @ `[172.0, 152.0, 356.0]`
  - `[4]` occ `X_Carriage_Hotend:1` path `[206]` @ `[172.0, 152.0, 316.0]`
- **`Cable_LCD_Ribbon_1`** (route `322`, `{'kind': 'ribbon', 'thickness': 1.2, 'width': 12.7}`, `7` anchors):
  - `[0]` occ `RAMPS_Mount:1` path `[2, 250, 252]` @ `[346.0, 372.0, 122.0]` (normal=[0.0, 1.0, 0.0])
  - `[1]` occ `RAMPS_Mount:1` path `[2, 250, 252]` @ `[346.0, 372.0, 62.0]` (round R=6.0)
  - `[2]` occ `RAMPS_Mount:1` path `[2, 250, 252]` @ `[318.0, 372.0, 62.0]` (round R=6.0)
  - `[3]` occ `Frame_2020:1` path `[2]` @ `[318.0, 318.0, 40.0]` (round R=8.0)
  - `[4]` occ `Frame_2020:1` path `[2]` @ `[318.0, 36.0, 40.0]` (round R=8.0)
  - `[5]` occ `LCD2004_PCB_APPROX:1` path `[2, 250, 265]` @ `[240.0, 36.0, 40.0]` (round R=8.0)
  - `[6]` occ `LCD2004_PCB_APPROX:1` path `[2, 250, 265]` @ `[240.0, 22.0, 46.0]`
- **`Cable_PSU_12V_Red`** (route `324`, `OD=3.4 mm`, `9` anchors):
  - `[0]` occ `PSU_MeanWell_SE450:1` path `[2, 250, 258]` @ `[40.0, 285.0, 52.0]`
  - `[1]` occ `PSU_MeanWell_SE450:1` path `[2, 250, 258]` @ `[40.0, 294.0, 26.0]`
  - `[2]` occ `PSU_MeanWell_SE450:1` path `[2, 250, 258]` @ `[74.0, 294.0, 26.0]`
  - `[3]` occ `PSU_MeanWell_SE450:1` path `[2, 250, 258]` @ `[74.0, 260.0, 26.0]`
  - `[4]` occ `RAMPS_Mount:1` path `[2, 250, 252]` @ `[349.0, 260.0, 26.0]`
  - `[5]` occ `RAMPS_Mount:1` path `[2, 250, 252]` @ `[349.0, 316.0, 26.0]`
  - `[6]` occ `RAMPS_Mount:1` path `[2, 250, 252]` @ `[349.0, 316.0, 246.0]`
  - `[7]` occ `RAMPS_Mount:1` path `[2, 250, 252]` @ `[363.0, 376.0, 246.0]`
  - `[8]` occ `RAMPS_Mount:1` path `[2, 250, 252]` @ `[363.0, 376.0, 234.0]`
- **`Cable_PSU_12V_Black`** (route `326`, `OD=3.4 mm`, `9` anchors):
  - `[0]` occ `PSU_MeanWell_SE450:1` path `[2, 250, 258]` @ `[48.0, 285.0, 52.0]`
  - `[1]` occ `PSU_MeanWell_SE450:1` path `[2, 250, 258]` @ `[48.0, 302.0, 26.0]`
  - `[2]` occ `PSU_MeanWell_SE450:1` path `[2, 250, 258]` @ `[81.0, 302.0, 26.0]`
  - `[3]` occ `PSU_MeanWell_SE450:1` path `[2, 250, 258]` @ `[81.0, 268.0, 26.0]`
  - `[4]` occ `RAMPS_Mount:1` path `[2, 250, 252]` @ `[342.0, 268.0, 26.0]`
  - `[5]` occ `RAMPS_Mount:1` path `[2, 250, 252]` @ `[342.0, 316.0, 26.0]`
  - `[6]` occ `RAMPS_Mount:1` path `[2, 250, 252]` @ `[342.0, 316.0, 246.0]`
  - `[7]` occ `RAMPS_Mount:1` path `[2, 250, 252]` @ `[356.0, 376.0, 246.0]`
  - `[8]` occ `RAMPS_Mount:1` path `[2, 250, 252]` @ `[356.0, 376.0, 234.0]`

### E. Master Assembly Complete External Link Table (`49/49` Links)
| Comp ID | Component Name | Relative Link Path | Config Row | Assembly Color (RGB) |
|---|---|---|---|---|
| `29` | `Corner_3Way_2020` | `../parametric/3-way-2020.sc` | — | `[236, 236, 230]` |
| `43` | `Z_Shaft_Clamp` | `../parametric/Z_Shaft_Clamp_v1.2.sc` | — | `[82, 115, 61]` |
| `49` | `Z_Motor_Mount` | `../parametric/Z_Motor_v1.1.sc` | — | `[236, 236, 230]` |
| `52` | `Z_NEMA17` | `../hardware/vitamins/nema17_40mm.sc` | — | source/default |
| `55` | `Z_Endstop_Holder_APPROX` | `../as_built/printed_parts/Z_Endstop_Holder_APPROX.sc` | — | source/default |
| `58` | `Z_Endstop_Microswitch_APPROX` | `../hardware/vitamins/microswitch_submini_APPROX.sc` | — | source/default |
| `64` | `Z_Coupler_5x8` | `../hardware/vitamins/coupler_5x8.sc` | — | source/default |
| `80` | `Bed_Corner_Brk` | `../parametric/Bed_Corner_Bracket_M4.sc` | — | `[236, 236, 230]` |
| `86` | `Z_Nut_Mount` | `../parametric/Z_nut_mount_v1.1.sc` | — | `[236, 236, 230]` |
| `89` | `Z_T8_Brass_Nut` | `../hardware/vitamins/t8_brass_nut.sc` | — | source/default |
| `92` | `Bed_Support` | `../parametric/Bed_Support_v1.1.sc` | — | `[236, 236, 230]` |
| `101` | `Z_Carriage_Orig` | `../parametric/Z_Carriage_v1.1.sc` | `As_Built_STL` (id `13`) | `[82, 115, 61]` |
| `105` | `Z_LM12LUU` | `../hardware/vitamins/lm12luu.sc` | — | source/default |
| `109` | `Z_Carriage_Clamp` | `../parametric/Z_Carriage_clamp_v1.1.sc` | — | `[82, 115, 61]` |
| `117` | `Z_Carriage_Printed_Bushing` | `../retrofits/z_bushing/HyperCube_Z_Carriage_Printed_Bushing.sc` | — | source/default |
| `129` | `Y_Shaft_Clamp_FL` | `../parametric/Y_Shaft_Clamp.sc` | `Left_Motor` (id `18`) | `[236, 236, 230]` |
| `132` | `Y_Shaft_Clamp` | `../parametric/Y_Shaft_Clamp.sc` | `Standard` (id `17`) | `[236, 236, 230]` |
| `137` | `XY_Motor_Left_Mnt` | `../parametric/XY_Motor_Mount.sc` | `Left` (id `26`) | `[82, 115, 61]` |
| `140` | `XY_NEMA17_L` | `../hardware/vitamins/nema17_40mm.sc` | — | source/default |
| `143` | `XY_L_RearCap_APPROX` | `../hardware/vitamins/motor_rear_cap_APPROX.sc` | — | source/default |
| `146` | `XY_Motor_Right_Mnt` | `../parametric/XY_Motor_Mount.sc` | `Right` (id `27`) | `[82, 115, 61]` |
| `150` | `XY_Idler_Mnt` | `../parametric/XY_Idler.sc` | — | `[82, 115, 61]` |
| `154` | `F623ZZ_Idler` | `../hardware/vitamins/f623zz.sc` | — | source/default |
| `164` | `Y_EndStop_Nano` | `../parametric/Rod_Endstop_Holder.sc` | `EndStopNano_8mm` (id `19`) | `[236, 236, 230]` |
| `169` | `GT2_Pulley_L` | `../hardware/vitamins/gt2_20t_pulley.sc` | — | source/default |
| `174` | `GT2_Pulley_R` | `../hardware/vitamins/gt2_20t_pulley.sc` | — | source/default |
| `179` | `XY_Joiner_8mm` | `../parametric/XY_Joiner.sc` | `Joiner_8mm_AsBuilt` (id `63`) | `[236, 236, 230]` |
| `183` | `XY_Clamp` | `../parametric/XY_Clamp_v1.1.sc` | — | `[82, 115, 61]` |
| `187` | `Y_LM8LUU` | `../hardware/vitamins/lm8luu.sc` | — | source/default |
| `207` | `X_Carriage_Body` | `../parametric/X_Carriage_v1.2.sc` | — | `[82, 115, 61]` |
| `210` | `X_BeltClamp` | `../parametric/X_Carriage_beltclamp.sc` | — | `[82, 115, 61]` |
| `213` | `X_LM8UU` | `../hardware/vitamins/lm8uu.sc` | — | source/default |
| `219` | `E3D_Mount` | `../parametric/E3D_mount_v1.1.sc` | — | `[236, 236, 230]` |
| `222` | `E3D_Clamp` | `../parametric/E3D_clamp.sc` | — | `[236, 236, 230]` |
| `225` | `E3D_V6_APPROX` | `../hardware/vitamins/e3d_v6_hotend_APPROX.sc` | — | source/default |
| `228` | `Fan_3010_APPROX` | `../hardware/vitamins/fan_3010_APPROX.sc` | — | source/default |
| `231` | `Fan_5015_APPROX` | `../hardware/vitamins/fan_5015_APPROX.sc` | — | source/default |
| `241` | `Extruder_Mount` | `../parametric/2020_Extruder_Motor_Mount.sc` | — | `[230, 148, 168]` |
| `246` | `MK8_Extruder_APPROX` | `../hardware/vitamins/mk8_extruder_APPROX.sc` | — | source/default |
| `251` | `RAMPS_Mount` | `../parametric/RAMPS_mount.sc` | — | `[230, 148, 168]` |
| `254` | `RAMPS_14_Mega` | `../hardware/vitamins/ramps14.sc` | — | source/default |
| `257` | `PSU_MeanWell_SE450` | `../hardware/vitamins/meanwell_se450_12.sc` | — | source/default |
| `260` | `LCD_Mount` | `../parametric/RepRapDiscount_LCD_mount.sc` | — | `[229, 136, 168]` |
| `264` | `LCD2004_PCB_APPROX` | `../hardware/vitamins/lcd2004_pcb_APPROX.sc` | — | source/default |
| `269` | `M5x10_SHCS` | `../hardware/vitamins/m5x10_shcs.sc` | — | source/default |
| `289` | `M5x8_SHCS` | `../hardware/vitamins/m5x8_shcs.sc` | — | source/default |
| `293` | `M3x10_SHCS` | `../hardware/vitamins/m3x10_shcs.sc` | — | source/default |
| `305` | `M3x30_SHCS` | `../hardware/vitamins/m3x30_shcs.sc` | — | source/default |
| `309` | `M3x16_SHCS` | `../hardware/vitamins/m3x16_shcs.sc` | — | source/default |

### F. Complete Native Parametric `.sc` Library Inventory (`34` Files: `21` Core + `10` Optional + `3` Pre-Existing)
Every file below is a verified watertight single-solid (`closed = true`, `0` non-manifold edges, `0` timeline errors/warnings, all sketches `dof = 0`) native SolidCraft `.sc` model.

- **`cad/parametric/2020_Extruder_Motor_Mount.sc`** (`299 KB`, `40` total / `40` user params):
  - Params: `total_w=86.00 mm`; `flange_d=20.00 mm`; `flange_t=3.00 mm`; `back_y=2.00 mm`; `front_y=-39.00 mm`; `plate_h=42.00 mm`; `wall_t=1.50 mm`; `motor_box_w=46.00 mm`; `ear_r=5.00 mm`; `corner_r=0.75 mm`; `notch_w=18.00 mm`; `notch_y=-26.00 mm`; `mount_pitch=66.00 mm`; `m5_y=-8.00 mm`; `m5_hole_d=5.20 mm`; `motor_cz=21.50 mm`; `motor_pitch=31.00 mm`; `pilot_d=23.00 mm`; `m3_hole_d=3.0755 mm`; `bottom_chamfer=0.50 mm`; `inner_r=0.50 mm`; `half_w=total_w / 2`; `box_hw=motor_box_w / 2`; `inner_hw=box_hw - wall_t`; `plate_y_in=back_y - wall_t`; `plate_y_mid=back_y - wall_t / 2`; `flange_y_front=back_y - flange_d`; `notch_hw=notch_w / 2`; `lip_r=wall_t / 2`; `gusset_k=plate_h - bottom_chamfer - plate_y_in`; `gusset_kc=gusset_k - lip_r * sqrt(2)`; `gusset_cx=inner_hw + lip_r`; `fillet_r_eff=lip_r + inner_r`; `fillet_z0=plate_y_in - inner_r + gusset_kc`; `fillet_dz=plate_h - bottom_chamfer - fillet_z0`; `fillet_dx=fillet_r_eff - sqrt(fillet_r_eff * fillet_r_eff - fillet_dz * fillet_dz / 2)`; `fillet_torus_R=(fillet_dx * fillet_dx + fillet_dz * fillet_dz) / (2 * fillet_dx)`; `fillet_torus_cx=inner_hw - inner_r + fillet_torus_R`; `d8=m5_hole_d`; `d9=m5_hole_d`
- **`cad/parametric/3-way-2020.sc`** (`92 KB`, `25` total / `25` user params):
  - Params: `ext_size=20.00 mm`; `wall_t=5.00 mm`; `arm_len=50.00 mm`; `m5_hole_d=5.50 mm`; `center_hole_d=6.50 mm`; `hole_offset_far=38.00 mm`; `rib_w=6.00 mm`; `rib_h=5.00 mm`; `rib_hole_clr=3.50 mm`; `outer_span=arm_len + wall_t`; `z_post_out=wall_t + ext_size`; `inner_wall_out=ext_size + 2 * wall_t`; `rail_c=wall_t + ext_size / 2`; `rail_mid_z=ext_size / 2`; `hole_far_xy=wall_t + hole_offset_far`; `rib_end_z=hole_offset_far - rib_hole_clr`; `rib_end_xy=wall_t + rib_end_z`; `horiz_rib_start=z_post_out - rib_h`; `d14=center_hole_d`; `d15=m5_hole_d`; `d16=m5_hole_d`; `d19=m5_hole_d`; `d20=m5_hole_d`; `d23=m5_hole_d`; `d24=m5_hole_d`
- **`cad/parametric/Bed_Corner_Bracket_M4.sc`** (`49 KB`, `16` total / `16` user params):
  - Params: `leg_len=18.00 mm`; `bracket_w=18.00 mm`; `flange_t=4.00 mm`; `side_wall_t=3.00 mm`; `end_flat=2.50 mm`; `end_bevel_y=0.50 mm`; `guide_w=4.70 mm`; `guide_depth=1.00 mm`; `guide_tip_setback=1.00 mm`; `guide_nose=2.00 mm`; `hole_offset=12.50 mm`; `bolt_d=4.40 mm`; `bevel_x0=leg_len - guide_tip_setback * end_bevel_y / (guide_depth + end_bevel_y)`; `recess_w=bracket_w - 2 * side_wall_t`; `d8=bolt_d`; `d11=bolt_d`
- **`cad/parametric/Bed_Support_v1.1.sc`** (`70 KB`, `18` total / `18` user params):
  - Params: `bed_arm_len=15.00 mm`; `slot_arm_len=25.00 mm`; `total_y=25.00 mm`; `part_h=10.00 mm`; `spine_t=5.00 mm`; `bed_arm_t=4.50 mm`; `slot_arm_t=5.00 mm`; `bend_r=3.00 mm`; `end_r=3.00 mm`; `m5_y=15.00 mm`; `m5_hole_d=5.30 mm`; `m3_x=-11.50 mm`; `m3_hole_d=3.30 mm`; `slot_x=15.00 mm`; `slot_w=5.50 mm`; `slot_floor_z=2.50 mm`; `d8=m3_hole_d`; `d11=m5_hole_d`
- **`cad/parametric/E3D_clamp.sc`** (`93 KB`, `23` total / `23` user params):
  - Params: `clamp_l=38.00 mm`; `clamp_w=12.00 mm`; `clamp_h=11.75 mm`; `corner_r=2.45 mm`; `groove_cz=12.00 mm`; `groove_outer_d=16.20 mm`; `groove_neck_d=12.20 mm`; `neck_y_lo=-3.00 mm`; `neck_y_hi=2.00 mm`; `bolt_pitch=26.00 mm`; `bolt_hole_d=3.00 mm`; `cbore_d=6.50 mm`; `cbore_depth=3.25 mm`; `bottom_chamfer=0.50 mm`; `half_l=clamp_l / 2`; `half_w=clamp_w / 2`; `bx=bolt_pitch / 2`; `r_cbore=cbore_d / 2`; `r_bolt=bolt_hole_d / 2`; `cone_z_top=cbore_depth + (r_cbore - r_bolt)`; `d6=groove_neck_d`; `d9=groove_outer_d`; `d12=groove_outer_d`
- **`cad/parametric/E3D_mount_v1.1.sc`** (`313 KB`, `83` total / `83` user params):
  - Params: `base_w=45.00 mm`; `base_h=45.00 mm`; `base_t=7.00 mm`; `base_r=4.00 mm`; `br_tab_w=8.00 mm`; `br_tab_ext=8.00 mm`; `br_tab_r=1.00 mm`; `fan_arm_x=-5.75 mm`; `fan_arm_w=9.00 mm`; `fan_hole_y=49.50 mm`; `fan_hole_d=4.50 mm`; `arm_slot_x1=-8.50 mm`; `arm_slot_w=2.00 mm`; `arm_slot_y1=43.00 mm`; `arm_slot_h=3.00 mm`; `mount_pitch_x=17.00 mm`; `mount_pitch_y=19.00 mm`; `m3_hole_d=3.30 mm`; `hex_af=5.60 mm`; `hex_floor_z=3.00 mm`; `duct_hole_x=13.50 mm`; `duct_hole_y=-18.50 mm`; `duct_hole_d=2.90 mm`; `tower_y_w=12.00 mm`; `tower_top_w=38.00 mm`; `tower_r=2.50 mm`; `tower_taper_z=27.00 mm`; `tower_top_z=32.50 mm`; `window_w=19.50 mm`; `window_z_top=22.20 mm`; `groove_cz=33.00 mm`; `groove_outer_d=16.20 mm`; `groove_neck_d=12.20 mm`; `neck_y_lo=-3.00 mm`; `neck_y_hi=2.00 mm`; `clamp_pitch=26.00 mm`; `clamp_bore_z_bot=18.50 mm`; `clamp_nut_w=6.00 mm`; `clamp_nut_z_lo=24.50 mm`; `clamp_nut_h=3.00 mm`; `sensor_y1=-25.375 mm`; `sensor_y2=-18.025 mm`; `sensor_z=3.75 mm`; `sensor_bore_x0=16.50 mm`; `sensor_nut_x1=17.50 mm`; `sensor_nut_w=2.60 mm`; `sensor_nut_af=5.75 mm`; `bottom_chamfer=0.50 mm`; `bhw=base_w / 2`; `bhh=base_h / 2`; `br_x0=bhw - br_tab_w`; `br_y_bot=-(bhh + br_tab_ext)`; `arm_hw=fan_arm_w / 2`; `tw_hw_top=tower_top_w / 2`; `tw_hy=tower_y_w / 2`; `mx=mount_pitch_x / 2`; `my=mount_pitch_y / 2`; `hex_r=hex_af / sqrt(3)`; `hex_hh=hex_af / 2`; `cx=clamp_pitch / 2`; `cnut_hw=clamp_nut_w / 2`; `cnut_r=clamp_nut_w / sqrt(3)`; `cnut_z_hi=clamp_nut_z_lo + clamp_nut_h`; `cnut_bridge_h=(clamp_nut_w - 0.10 mm - m3_hole_d) / 2`; `cnut_br_r=m3_hole_d / 2 + cnut_bridge_h`; `snut_hy=sensor_nut_af / 2`; `snut_r=sensor_nut_af / sqrt(3)`; `d11=groove_neck_d`; `d14=groove_outer_d`; `d17=groove_outer_d`; `d20=m3_hole_d`; `d21=m3_hole_d`; `d34=2 * cnut_br_r`; `d35=2 * cnut_br_r`; `d39=m3_hole_d`; `d40=m3_hole_d`; `d41=m3_hole_d`; `d42=m3_hole_d`; `d43=duct_hole_d`; `d44=duct_hole_d`; `d45=fan_hole_d`; `d52=m3_hole_d`; `d53=m3_hole_d`
- **`cad/parametric/RAMPS_mount.sc`** (`432 KB`, `44` total / `44` user params):
  - Params: `wall_t=5.00 mm`; `wall_h=17.00 mm`; `wall_x_out=-9.00 mm`; `wall_y_bot=-111.00 mm`; `wall_y_top=5.00 mm`; `pcb_w=53.30 mm`; `pad_h=5.00 mm`; `pad_r=5.00 mm`; `m3_hole_d=3.50 mm`; `hole2_y=-82.50 mm`; `hole3_x=48.30 mm`; `hole3_y=-81.20 mm`; `arm_t=5.00 mm`; `arm1_y1=-15.25 mm`; `arm_pitch_y=57.00 mm`; `arm_h=20.50 mm`; `win_w=10.00 mm`; `win_h=6.50 mm`; `win_cz=10.00 mm`; `bottom_chamfer=0.50 mm`; `end_bevel=5.00 mm`; `arm_gusset=1.50 mm`; `wall_x_in=wall_x_out + wall_t`; `wall_y_in=wall_y_bot + wall_t`; `arm1_y2=arm1_y1 + arm_t`; `arm2_y1=arm1_y1 - arm_pitch_y`; `arm2_y2=arm2_y1 + arm_t`; `arm_notch_hw=1.75 mm`; `arm_notch_h=2.00 mm`; `arm_x_max=50.50 mm`; `arm_cap_x=-7.00 mm`; `arm_mid_x=(wall_x_in + arm_x_max - 3.00 mm) / 2`; `pad1_cb_r=3.50 mm`; `pad1_cb_y=1.50 mm`; `pad3_cb_r=2.50 mm`; `pad3_cb_x=0.70 mm`; `pad3_cb_y=0.80 mm`; `pin_notch_x=43.50 mm`; `pin_notch_y=-94.50 mm`; `pin_notch_d=4.1232 mm`; `d28=m3_hole_d`; `d29=m3_hole_d`; `d30=m3_hole_d`; `d33=pin_notch_d`
- **`cad/parametric/RepRapDiscount_LCD_mount.sc`** (`96 KB`, `50` total / `50` user params):
  - Params: `tilt_deg=33.00`; `ext_size=20.00 mm`; `bracket_t=10.00 mm`; `spine_t=5.00 mm`; `spine_top_y=60.00 mm`; `clamp_wall_t=5.00 mm`; `gusset_t=4.00 mm`; `clip_u_shift=-0.13164 mm`; `boss_h=4.00 mm`; `boss_w=8.00 mm`; `hole1_y=6.25 mm`; `hole2_y=56.00 mm`; `m3_hole_d=3.50 mm`; `m3_drill_past=1.00 mm`; `nut_x_start=1.00 mm`; `nut_t=2.50 mm`; `nut_af=6.00 mm`; `m5_slot_w=5.00 mm`; `slot_floor_z=4.00 mm`; `bottom_chamfer=0.50 mm`; `ca=cos(tilt_deg)`; `sa=sin(tilt_deg)`; `u0=spine_t * ca + clip_u_shift`; `v0=-spine_t * sa`; `p_x0_y=(u0 - clamp_wall_t) / sa`; `p_bot_l_x=(u0 - clamp_wall_t) * ca - (v0 - ext_size) * sa`; `p_bot_l_y=(u0 - clamp_wall_t) * sa + (v0 - ext_size) * ca`; `p_bot_r_x=u0 * ca - (v0 - ext_size) * sa`; `p_bot_r_y=u0 * sa + (v0 - ext_size) * ca`; `p_in_x=u0 * ca - v0 * sa`; `p_in_y=u0 * sa + v0 * ca`; `p_far_x=(u0 + ext_size) * ca - v0 * sa`; `p_far_y=(u0 + ext_size) * sa + v0 * ca`; `p_top_y=(u0 + ext_size - spine_t * ca) / sa`; `w1_y=(v0 + clamp_wall_t + spine_t * sa) / ca`; `w2_x=(u0 + ext_size - gusset_t) * ca - (v0 + clamp_wall_t) * sa`; `w2_y=(u0 + ext_size - gusset_t) * sa + (v0 + clamp_wall_t) * ca`; `w3_y=(u0 + ext_size - gusset_t - spine_t * ca) / sa`; `s1_u1=u0 - clamp_wall_t - 2 mm`; `s1_u2=u0 + 2 mm`; `s1_v1=v0 - ext_size / 2 - m5_slot_w / 2`; `s1_v2=v0 - ext_size / 2 + m5_slot_w / 2`; `s2_u1=u0 + ext_size / 2 - m5_slot_w / 2`; `s2_u2=u0 + ext_size / 2 + m5_slot_w / 2`; `s2_v1=v0 - 2 mm`; `s2_v2=v0 + 40 mm`; `nut_z_side=bracket_t / 2 - (nut_af / 2) / sqrt(3)`; `nut_z_tip=bracket_t / 2 - nut_af / sqrt(3)`; `d12=m3_hole_d`; `d13=m3_hole_d`
- **`cad/parametric/Rod_Endstop_Holder.sc`** (`101 KB`, `48` total / `48` user params · configs: `['EndStopNano_8mm', 'EndStopNano_10mm', 'Z_Endstop_12mm']`):
  - Params: `rod_d=8.00 mm`; `rod_clearance=0.10 mm`; `clip_open_ratio=0.8335`; `rod_to_switch_wall=1.50 mm`; `switch_w=13.20 mm`; `switch_d=6.20 mm`; `switch_h=6.00 mm`; `part_height=14.00 mm`; `back_wall=2.25 mm`; `side_wall_min=2.40 mm`; `clip_wall=3.95 mm`; `jaw_lead_in=1.20 mm`; `front_r=3.00 mm`; `back_chamfer=2.00 mm`; `back_fillet=1.00 mm`; `wire_cav_w=11.00 mm`; `pin_slot_w=12.00 mm`; `slit_w=2.00 mm`; `slit_r=1.00 mm`; `arch_r=3.00 mm`; `cav_blend_r=1.00 mm`; `z_shift=0.00 mm`; `rod_r=(rod_d + rod_clearance) / 2`; `clip_open=rod_d * clip_open_ratio`; `y_clip_lip=-sqrt(rod_r * rod_r - (clip_open / 2) * (clip_open / 2))`; `jaw_y=y_clip_lip - jaw_lead_in`; `w_sw=switch_w + 2 * side_wall_min`; `w_rod=rod_d + rod_clearance + 2 * clip_wall`; `body_w=(w_sw + w_rod + abs(w_sw - w_rod)) / 2`; `half_w=body_w / 2`; `y_pocket_front=rod_r + rod_to_switch_wall`; `y_pocket_back=y_pocket_front + switch_d`; `y_back=y_pocket_back + back_wall`; `bf_d=back_fillet * (sqrt(2) - 1)`; `bf_s=back_fillet / sqrt(2)`; `z_top=part_height / 2 + z_shift`; `z_bot=-part_height / 2 + z_shift`; `z_shelf=z_top - switch_h`; `z_pin_bot=z_shift - 3.0 mm`; `z_cav_fillet=z_shift - 4.0 mm`; `z_cav_step=z_shift - 5.0 mm`; `z_arch_top=z_shift - 3.0 mm`; `z_slit_bot=z_arch_top + slit_r`; `z_slit_top=z_top - slit_r`; `y_pin_front=y_pocket_front + 2.50 mm`; `pin_arc_span=sqrt(cav_blend_r * cav_blend_r - (cav_blend_r - (pin_slot_w - wire_cav_w) / 2) * (cav_blend_r - (pin_slot_w - wire_cav_w) / 2))`; `y_arc_start=y_pin_front - pin_arc_span`; `z_arc_bot=z_pin_bot - pin_arc_span`
- **`cad/parametric/XY_Clamp_v1.1.sc`** (`89 KB`, `24` total / `24` user params):
  - Params: `clamp_l=40.00 mm`; `clamp_w=29.00 mm`; `clamp_h=10.00 mm`; `flange_h=7.00 mm`; `center_rib_l=22.00 mm`; `center_bar_w=15.00 mm`; `corner_chamfer=3.00 mm`; `y_bearing_od=15.45 mm`; `clamp_pitch_x=30.50 mm`; `clamp_pitch_y=22.50 mm`; `m3_hole_d=3.30 mm`; `bottom_chamfer=0.50 mm`; `half_l=clamp_l / 2`; `half_w=clamp_w / 2`; `rib_hl=center_rib_l / 2`; `bar_hw=center_bar_w / 2`; `r_bearing=y_bearing_od / 2`; `cradle_y_ch=sqrt(r_bearing * r_bearing - bottom_chamfer * bottom_chamfer)`; `hx=clamp_pitch_x / 2`; `hy=clamp_pitch_y / 2`; `d12=m3_hole_d`; `d13=m3_hole_d`; `d14=m3_hole_d`; `d15=m3_hole_d`
- **`cad/parametric/XY_Idler.sc`** (`156 KB`, `60` total / `60` user params):
  - Params: `back_x=-26.50 mm`; `flange_t=5.00 mm`; `flange_y_max=-6.50 mm`; `flange_y_min=-21.50 mm`; `flange_h=33.00 mm`; `flange_r=3.00 mm`; `z_pad_h=0.50 mm`; `z_pad_w=10.00 mm`; `m5_y=-16.50 mm`; `m5_pitch=14.50 mm`; `m5_hole_d=5.30 mm`; `axle_x=-15.25 mm`; `axle_y=-30.00 mm`; `axle_d=3.30 mm`; `boss_r=4.50 mm`; `arm_slope=0.70`; `arm_upper_hw=4.3604 mm`; `arm_lower_hw=4.3829 mm`; `belt_slot_h=9.00 mm`; `belt_plane_gap=14.00 mm`; `end_step_h=1.00 mm`; `step_dist_bot=4.5466 mm`; `step_dist_top=4.6918 mm`; `spacer_d=4.80 mm`; `spacer_h=0.50 mm`; `back_chamfer=0.50 mm`; `x_ch=back_x + back_chamfer`; `x_front=back_x + flange_t`; `z_mid=flange_h / 2`; `mid_ear_t=belt_plane_gap - belt_slot_h`; `z_slot1_lo=z_mid - mid_ear_t / 2 - belt_slot_h`; `z_slot1_hi=z_mid - mid_ear_t / 2`; `z_slot2_lo=z_mid + mid_ear_t / 2`; `z_slot2_hi=z_mid + mid_ear_t / 2 + belt_slot_h`; `pad_ramp=z_pad_h * sqrt(5)`; `arm_inv_len=1 / sqrt(1 + arm_slope * arm_slope)`; `ux=arm_inv_len`; `uy=-arm_slope * arm_inv_len`; `nx=arm_slope * arm_inv_len`; `ny=arm_inv_len`; `t_up=sqrt(boss_r * boss_r - arm_upper_hw * arm_upper_hw)`; `t_lo=sqrt(boss_r * boss_r - arm_lower_hw * arm_lower_hw)`; `up_arc_x=axle_x + t_up * ux + arm_upper_hw * nx`; `up_arc_y=axle_y + t_up * uy + arm_upper_hw * ny`; `lo_arc_x=axle_x + t_lo * ux - arm_lower_hw * nx`; `lo_arc_y=axle_y + t_lo * uy - arm_lower_hw * ny`; `up_y_at_front=up_arc_y - arm_slope * (x_front - up_arc_x)`; `lo_y_at_xch=lo_arc_y - arm_slope * (x_ch - lo_arc_x)`; `lo_y_at_back=lo_y_at_xch + back_chamfer / ny`; `step_bot_cx=axle_x - step_dist_bot * ux`; `step_bot_cy=axle_y - step_dist_bot * uy`; `step_top_cx=axle_x - step_dist_top * ux`; `step_top_cy=axle_y - step_dist_top * uy`; `d19=spacer_d`; `d22=spacer_d`; `d25=spacer_d`; `d28=spacer_d`; `d31=axle_d`; `d34=m5_hole_d`; `d35=m5_hole_d`
- **`cad/parametric/XY_Joiner.sc`** (`352 KB`, `68` total / `68` user params · configs: `['Joiner_8mm_AsBuilt', 'Joiner_10mm_AsBuilt', 'Joiner_8mm_Reforged']`):
  - Params: `x_rod_bore_d=8.30 mm`; `x_rod_pitch=51.50 mm`; `rod_boss_r=8.25 mm`; `rod_tower_h=16.50 mm`; `y_bearing_od=15.45 mm`; `clamp_l=40.00 mm`; `clamp_w=29.00 mm`; `z_bot=-2.25 mm`; `pad_z_top=6.50 mm`; `base_z_top=9.00 mm`; `base_bar_w=16.00 mm`; `tower_w=22.00 mm`; `corner_chamfer=3.00 mm`; `clamp_pitch_x=30.50 mm`; `clamp_pitch_y=22.50 mm`; `m3_clamp_d=3.30 mm`; `slit_x_in=2.00 mm`; `slit_w=1.25 mm`; `slit_relief_y=1.00 mm`; `pinch_y=18.75 mm`; `pinch_z=6.00 mm`; `pinch_hole_d=3.50 mm`; `belt_plane_gap=13.00 mm`; `lower_axle_x=6.00 mm`; `lower_axle_z=18.75 mm`; `upper_axle_x=-6.00 mm`; `idler_axle_d=3.50 mm`; `idler_slot_w=9.00 mm`; `fork_wall_t=2.75 mm`; `spacer_d=5.50 mm`; `spacer_h=0.30 mm`; `tower_top_margin=5.00 mm`; `bottom_chamfer=0.50 mm`; `half_l=clamp_l / 2`; `half_w=clamp_w / 2`; `tower_hw=tower_w / 2`; `bar_hw=base_bar_w / 2`; `rod_cy=x_rod_pitch / 2`; `rod_z_top=z_bot + rod_tower_h`; `r_bearing=y_bearing_od / 2`; `cradle_y_ch=sqrt(r_bearing * r_bearing - bottom_chamfer * bottom_chamfer)`; `z_ch=z_bot + bottom_chamfer`; `slit_x_out=slit_x_in + slit_w`; `hx=clamp_pitch_x / 2`; `hy=clamp_pitch_y / 2`; `upper_axle_z=lower_axle_z + belt_plane_gap`; `tower_z_top=upper_axle_z + tower_top_margin`; `y_lo_out=-(fork_wall_t + idler_slot_w)`; `y_lo_in=-fork_wall_t`; `y_hi_in=fork_wall_t`; `y_hi_out=fork_wall_t + idler_slot_w`; `z_lo_bay_top=lower_axle_z + 7.75 mm`; `z_open_bay_floor=lower_axle_z + 6.75 mm`; `z_hi_pocket_floor=upper_axle_z - 10.75 mm`; `d23=m3_clamp_d`; `d24=m3_clamp_d`; `d29=m3_clamp_d`; `d30=m3_clamp_d`; `d36=x_rod_bore_d`; `d45=x_rod_bore_d`; `d56=pinch_hole_d`; `d57=pinch_hole_d`; `d68=spacer_d`; `d71=spacer_d`; `d74=spacer_d`; `d77=spacer_d`; `d80=idler_axle_d`; `d83=idler_axle_d`
- **`cad/parametric/XY_Motor_Mount.sc`** (`174 KB`, `59` total / `59` user params · configs: `['Left', 'Right']`):
  - Params: `hand_sign=1`; `deck_t=6.00 mm`; `wall_h=31.00 mm`; `flange_t=5.00 mm`; `flange_x_out=-26.50 mm`; `wing_len=20.00 mm`; `wing_y_in=-1.50 mm`; `flange_y_outer=-26.50 mm`; `deck_x_max=23.50 mm`; `deck_y_far=27.50 mm`; `front_gusset_x=5.00 mm`; `inner_gusset_y=21.50 mm`; `inner_rib_t=2.00 mm`; `motor_cx=2.00 mm`; `motor_cy=6.00 mm`; `pilot_d=22.20 mm`; `motor_pitch=31.00 mm`; `m3_hole_d=3.30 mm`; `m5_y=-16.50 mm`; `m5_z1=11.00 mm`; `m5_z2=23.25 mm`; `m5_hole_d=5.30 mm`; `slot_cx=-36.50 mm`; `slot_cz=15.00 mm`; `slot_narrow_w=5.50 mm`; `slot_narrow_h=22.00 mm`; `slot_wide_w=6.50 mm`; `slot_wide_h=11.00 mm`; `left_tab_x=10.00 mm`; `left_tab_y=-23.50 mm`; `left_notch1_y=-16.50 mm`; `left_notch2_x=20.50 mm`; `left_notch2_y=-4.50 mm`; `clamp_pocket_d=2.00 mm`; `clamp_pocket_y1=-22.50 mm`; `clamp_pocket_y2=-10.50 mm`; `clamp_pocket_h=16.00 mm`; `bottom_chamfer=0.50 mm`; `flange_x_in=flange_x_out + flange_t`; `wing_x_out=flange_x_out - wing_len`; `wing_y_out=wing_y_in - flange_t`; `deck_y_near=flange_y_outer + flange_t`; `s_wing_in=wing_y_in * hand_sign`; `s_wing_out=wing_y_out * hand_sign`; `s_flange_out=flange_y_outer * hand_sign`; `s_deck_near=deck_y_near * hand_sign`; `s_deck_far=deck_y_far * hand_sign`; `s_inner_g_y=inner_gusset_y * hand_sign`; `s_motor_cy=motor_cy * hand_sign`; `s_m5_y=m5_y * hand_sign`; `fg_y_min=(s_flange_out + s_deck_near) / 2 - flange_t / 2`; `wing_y_min=(s_wing_in + s_wing_out) / 2 - flange_t / 2`; `d26=m5_hole_d`; `d27=m5_hole_d`; `d30=pilot_d`; `d31=m3_hole_d`; `d32=m3_hole_d`; `d33=m3_hole_d`; `d34=m3_hole_d`
- **`cad/parametric/X_Carriage_beltclamp.sc`** (`46 KB`, `12` total / `12` user params):
  - Params: `bar_w=6.00 mm`; `hole_pitch=13.25 mm`; `end_margin=2.75 mm`; `bar_t=2.50 mm`; `hole_d=3.00 mm`; `bottom_chamfer=0.50 mm`; `hole_chamfer=0.50 mm`; `bar_l=2 * (hole_pitch + end_margin)`; `straight_h=bar_t - bottom_chamfer`; `d6=hole_d`; `d7=hole_d`; `d8=hole_d`
- **`cad/parametric/X_Carriage_v1.2.sc`** (`549 KB`, `98` total / `98` user params):
  - Params: `plate_w=56.00 mm`; `plate_h=75.00 mm`; `base_t=6.00 mm`; `corner_r=3.00 mm`; `x_rod_pitch=51.50 mm`; `bearing_od_d=15.50 mm`; `cradle_cz=13.80 mm`; `cradle_z_top=12.75 mm`; `cradle_l=40.00 mm`; `cradle_inner_l=18.00 mm`; `cradle_y_out=35.50 mm`; `cradle_y_in=16.00 mm`; `rod_clamp_pitch_x=30.50 mm`; `rod_clamp_y=37.00 mm`; `clamp_ear_w=8.00 mm`; `clamp_ear_y_max=40.00 mm`; `ctr_boss_w=8.00 mm`; `ctr_boss_y_in=11.50 mm`; `ctr_hole_y=14.50 mm`; `toolhead_pitch_x=17.00 mm`; `toolhead_pitch_y=19.00 mm`; `m3_hole_d=3.30 mm`; `m3_tap_d=3.00 mm`; `cbore_d=6.50 mm`; `e3d_cbore_z=3.50 mm`; `ctr_cbore_z=2.50 mm`; `belt_clamp_w=6.00 mm`; `belt_clamp_h=13.75 mm`; `belt_clamp_y=16.00 mm`; `clamp_gusset_w=5.00 mm`; `belt_clamp_pitch=13.25 mm`; `belt_grip_z=13.00 mm`; `belt_grip_y1=4.00 mm`; `belt_grip_y2=10.50 mm`; `clamp_nut_af=5.60 mm`; `clamp_nut_z_hi=8.50 mm`; `clamp_nut_top_z=10.00 mm`; `clamp_bore_z_bot=3.75 mm`; `bridge_x1=13.00 mm`; `bridge_t=5.00 mm`; `bridge_h=16.75 mm`; `bridge_y=16.00 mm`; `bridge_ch=1.00 mm`; `bridge_gusset_w=5.00 mm`; `belt_slot_y1=3.50 mm`; `belt_slot_y2=10.00 mm`; `belt_slot_z1=11.00 mm`; `belt_slot_z2=13.50 mm`; `ear_cx=32.00 mm`; `ear_r=3.50 mm`; `ear1_cy=-17.75 mm`; `ear2_cy=1.25 mm`; `pcb_rec_depth=2.00 mm`; `pcb_rec1_x=24.00 mm`; `pcb_rec1_y1=-15.75 mm`; `pcb_rec1_y2=-0.75 mm`; `pcb_rec2_x=21.00 mm`; `pcb_rec2_y1=4.75 mm`; `pcb_rec2_y2=9.75 mm`; `tr_hole_x=24.75 mm`; `tr_hole_y=34.50 mm`; `bottom_chamfer=0.50 mm`; `phw=plate_w / 2`; `phh=plate_h / 2`; `rod_cy=x_rod_pitch / 2`; `cradle_hl=cradle_l / 2`; `cradle_ihl=cradle_inner_l / 2`; `rcx=rod_clamp_pitch_x / 2`; `ear_in_x=rcx - clamp_ear_w / 2`; `ear_out_x=rcx + clamp_ear_w / 2`; `tx=toolhead_pitch_x / 2`; `ty=toolhead_pitch_y / 2`; `clamp_x_in=-phw + belt_clamp_w`; `clamp_cx=-phw + belt_clamp_w / 2`; `bridge_x2=bridge_x1 + bridge_t`; `r_cbore=cbore_d / 2`; `r_m3=m3_hole_d / 2`; `ctr_cone_top=ctr_cbore_z + (r_cbore - r_m3)`; `d8=bearing_od_d`; `d9=bearing_od_d`; `d30=m3_tap_d`; `d31=m3_tap_d`; `d32=m3_tap_d`; `d45=m3_hole_d`; `d46=m3_hole_d`; `d47=m3_hole_d`; `d48=m3_hole_d`; `d49=m3_hole_d`; `d50=m3_hole_d`; `d51=m3_hole_d`; `d52=m3_hole_d`; `d53=m3_tap_d`; `d54=m3_tap_d`; `d55=m3_tap_d`; `d60=cbore_d`; `d61=cbore_d`; `d62=cbore_d`; `d63=cbore_d`
- **`cad/parametric/Y_Shaft_Clamp.sc`** (`124 KB`, `33` total / `33` user params · configs: `['Standard', 'Left_Motor']`):
  - Params: `rod_bore_d=8.20 mm`; `collar_wall=2.00 mm`; `collar_h=8.00 mm`; `flange_w=10.00 mm`; `flange_h=5.00 mm`; `ear_l_len=17.00 mm`; `ear_r_len=17.00 mm`; `ear_r_h=5.00 mm`; `step_x=7.25 mm`; `m5_l_x=11.25 mm`; `m5_r_x=11.25 mm`; `m5_hole_d=5.20 mm`; `shoulder_x_in=4.50 mm`; `shoulder_x_out=10.25 mm`; `pinch_hw=3.50 mm`; `pinch_y=11.00 mm`; `slit_w=1.00 mm`; `m3_hole_d=3.30 mm`; `m3_y=8.00 mm`; `m3_z=4.75 mm`; `bottom_chamfer=0.50 mm`; `r_in=rod_bore_d / 2`; `r_out=r_in + collar_wall`; `flange_hy=flange_w / 2`; `slit_hw=slit_w / 2`; `back_join_x=sqrt(r_out * r_out - flange_hy * flange_hy)`; `sh_join_y=sqrt(r_out * r_out - shoulder_x_in * shoulder_x_in)`; `pinch_join_y=sqrt(r_out * r_out - pinch_hw * pinch_hw)`; `slit_join_y=sqrt(r_in * r_in - slit_hw * slit_hw)`; `step_y=sh_join_y + (step_x - shoulder_x_in) / (shoulder_x_out - shoulder_x_in) * (flange_hy - sh_join_y)`; `d15=m5_hole_d`; `d16=m5_hole_d`; `d21=m3_hole_d`
- **`cad/parametric/Z_Carriage_clamp_v1.1.sc`** (`50 KB`, `19` total / `19` user params):
  - Params: `bearing_od=21.00 mm`; `wall_t=3.00 mm`; `bolt_pitch=26.00 mm`; `ear_margin=3.00 mm`; `clamp_h=12.00 mm`; `flange_t=5.00 mm`; `ear_y=8.00 mm`; `bolt_hole_d=3.30 mm`; `pocket_inner_x=10.00 mm`; `pocket_flat_h=3.00 mm`; `r_in=bearing_od / 2`; `r_out=r_in + wall_t`; `half_w=bolt_pitch / 2 + ear_margin`; `ear_dist=hypot(half_w, ear_y)`; `tang_len=sqrt(ear_dist * ear_dist - r_out * r_out)`; `tang_x=(r_out * r_out * half_w - r_out * ear_y * tang_len) / (ear_dist * ear_dist)`; `tang_y=(r_out * r_out * ear_y + r_out * half_w * tang_len) / (ear_dist * ear_dist)`; `d6=bolt_hole_d`; `d7=bolt_hole_d`
- **`cad/parametric/Z_Carriage_v1.1.sc`** (`153 KB`, `31` total / `31` user params · configs: `['As_Built_STL', 'Reforged_Symmetric']`):
  - Params: `cx=7.50 mm`; `cy=-58.00 mm`; `rod_offset=12.00 mm`; `mount_pitch=32.00 mm`; `flange_t=5.00 mm`; `carriage_L=63.00 mm`; `bearing_L=57.40 mm`; `bearing_od=21.30 mm`; `rod_pass_d=13.00 mm`; `ear_r=5.00 mm`; `ear_wing_y=12.00 mm`; `trough_flat_hw=5.00 mm`; `trough_slope_run=3.00 mm`; `m5_hole_d=5.30 mm`; `m3_hole_d=3.30 mm`; `clamp_pitch_x=26.00 mm`; `clamp_pitch_y=29.25 mm`; `clamp_y_asym=-0.125 mm`; `bottom_chamfer=0.50 mm`; `half_w=mount_pitch / 2`; `half_L=carriage_L / 2`; `ear_tan_dx=ear_r * 0.8`; `ear_tan_dy=ear_r * 0.6`; `d8=rod_pass_d`; `d11=bearing_od`; `d14=m5_hole_d`; `d15=m5_hole_d`; `d16=m3_hole_d`; `d17=m3_hole_d`; `d18=m3_hole_d`; `d19=m3_hole_d`
- **`cad/parametric/Z_Motor_v1.1.sc`** (`156 KB`, `39` total / `39` user params):
  - Params: `ls_offset=22.50 mm`; `rail_w=20.00 mm`; `motor_plate_w=44.00 mm`; `motor_front_y=21.50 mm`; `motor_plate_t=6.00 mm`; `rail_flange_t=5.00 mm`; `ear_t=5.00 mm`; `ear_ext_w=17.50 mm`; `ear_bevel=10.00 mm`; `gusset_t=5.00 mm`; `mount_pitch=65.00 mm`; `m5_hole_d=5.30 mm`; `motor_pitch=31.00 mm`; `pilot_d=22.20 mm`; `m3_hole_d=3.30 mm`; `slot_mid_w=10.00 mm`; `slot_mid_d=6.50 mm`; `slot_arc_cx=11.00 mm`; `slot_end_d=5.50 mm`; `bottom_chamfer=0.50 mm`; `plate_hw=motor_plate_w / 2`; `half_w=plate_hw + ear_ext_w`; `gusset_x_out=plate_hw + gusset_t`; `rail_inner_y=-ls_offset`; `ear_front_y=rail_inner_y + ear_t`; `rail_outer_y=rail_inner_y - rail_w`; `slot_cy=rail_inner_y - rail_w / 2`; `total_h=rail_flange_t + rail_w`; `gusset_run=total_h - motor_plate_t`; `gusset_front_y=ear_front_y + gusset_run`; `m5_cz=rail_flange_t + rail_w / 2`; `slot_end_r=slot_end_d / 2`; `d14=m5_hole_d`; `d15=m5_hole_d`; `d18=pilot_d`; `d19=m3_hole_d`; `d20=m3_hole_d`; `d21=m3_hole_d`; `d22=m3_hole_d`
- **`cad/parametric/Z_Shaft_Clamp_v1.2.sc`** (`115 KB`, `37` total / `37` user params):
  - Params: `z_rod_d=12.30 mm`; `rod_offset_y=23.75 mm`; `rail_w=20.00 mm`; `rail_inner_y=-22.50 mm`; `body_w=18.50 mm`; `base_t=5.00 mm`; `clamp_h=7.00 mm`; `tab_t=5.00 mm`; `gusset_size=2.50 mm`; `corner_r=5.00 mm`; `bottom_chamfer=0.50 mm`; `m5_hole_d=5.30 mm`; `m3_hole_d=3.30 mm`; `slit_w=1.75 mm`; `slit_x_inner=2.50 mm`; `cross_slit_w=1.00 mm`; `head_pocket_d=1.50 mm`; `head_pocket_l=7.00 mm`; `window_w=10.00 mm`; `window_h=6.50 mm`; `half_w=body_w / 2`; `rod_r=z_rod_d / 2`; `rail_outer_y=rail_inner_y - rail_w`; `m5_y=rail_inner_y - rail_w / 2`; `tab_front_y=rail_inner_y + tab_t`; `gusset_front_y=tab_front_y + gusset_size`; `rod_y=rail_inner_y + rod_offset_y`; `slit_x_outer=slit_x_inner + slit_w`; `slit_y1=rod_y - sqrt(rod_r * rod_r - slit_x_inner * slit_x_inner)`; `slit_y2=rod_y - sqrt(rod_r * rod_r - slit_x_outer * slit_x_outer)`; `pocket_y1=gusset_front_y + cross_slit_w`; `pocket_y2=pocket_y1 + head_pocket_l`; `m3_y=pocket_y1 + head_pocket_l / 2`; `total_h=base_t + rail_w`; `window_cz=base_t + rail_w / 2`; `d6=m5_hole_d`; `d19=m3_hole_d`
- **`cad/parametric/Z_nut_mount_v1.1.sc`** (`121 KB`, `44` total / `44` user params):
  - Params: `ls_offset=16.00 mm`; `rail_rear_y=-9.00 mm`; `rail_w=20.00 mm`; `body_w=42.00 mm`; `base_t=5.00 mm`; `nut_shelf_t=4.00 mm`; `ear_t=5.00 mm`; `ear_w=15.00 mm`; `ear_r=3.00 mm`; `mount_pitch=27.00 mm`; `m5_hole_d=5.30 mm`; `nut_flange_d=22.00 mm`; `nut_barrel_d=10.30 mm`; `nut_bcd=16.00 mm`; `m3_hole_d=3.30 mm`; `gusset_top_z=9.50 mm`; `front_nose_w=10.00 mm`; `front_tip_r=3.00 mm`; `slot_w=10.00 mm`; `slot_d=6.50 mm`; `bottom_chamfer=0.50 mm`; `half_w=body_w / 2`; `nut_r=nut_flange_d / 2`; `ear_front_y=rail_rear_y + ear_t`; `front_y=rail_rear_y - rail_w`; `slot_cy=rail_rear_y - rail_w / 2`; `ls_y=rail_rear_y + ls_offset`; `total_h=base_t + rail_w`; `m5_cz=base_t + rail_w / 2`; `m3_off=nut_bcd / (2 * sqrt(2))`; `ear_in_x=half_w - ear_w`; `fw_dx=half_w - front_nose_w / 2`; `fw_len=sqrt(fw_dx * fw_dx + rail_w * rail_w)`; `tip_cx=front_nose_w / 2 - front_tip_r * rail_w / (fw_len + fw_dx)`; `tip_cy=front_y + front_tip_r`; `tip_tx=tip_cx + front_tip_r * rail_w / fw_len`; `tip_ty=tip_cy - front_tip_r * fw_dx / fw_len`; `d14=m5_hole_d`; `d15=m5_hole_d`; `d18=nut_barrel_d`; `d19=m3_hole_d`; `d20=m3_hole_d`; `d21=m3_hole_d`; `d22=m3_hole_d`
- **`cad/parametric/optional/Bowden_Idler.sc`** (`159 KB`, `50` total / `50` user params):
  - Params: `origin_x=54.257130 mm`; `origin_y=32.314472 mm`; `arm_w=12.60 mm`; `arm_l=39.25 mm`; `tongue_t=2.25 mm`; `clevis_y_front=14.25 mm`; `clevis_y_back=22.25 mm`; `axle_z=11.00 mm`; `ear_r=4.00 mm`; `left_ear_t=2.20 mm`; `bearing_slot_w=4.80 mm`; `right_ear_t=3.00 mm`; `washer_t=0.40 mm`; `washer_od=4.90 mm`; `washer_id=3.30 mm`; `axle_bore_d=2.75 mm`; `cradle_r=7.717 mm`; `cradle_z_top=8.00 mm`; `rear_h=9.233 mm`; `rear_top_bevel=3.00 mm`; `rear_bot_bevel=5.00 mm`; `rear_step_y=30.55 mm`; `rear_cut_x=8.00 mm`; `rear_cut_z_lo=0.875 mm`; `rear_bevel_sum=12.048 mm`; `rear_corner_c=48.584 mm`; `pivot_y=33.75 mm`; `pivot_z=5.50 mm`; `pivot_d=3.30 mm`; `slot_cx=5.10 mm`; `slot_y1=6.875 mm`; `slot_y2=8.375 mm`; `slot_w=3.30 mm`; `chamfer=0.40 mm`; `axle_y=(clevis_y_front + clevis_y_back) / 2`; `slot_x2=left_ear_t + bearing_slot_w`; `right_ear_x2=slot_x2 + right_ear_t`; `ch_diag=chamfer / sqrt(2)`; `cradle_y_top=axle_y + sqrt(cradle_r^2 - (axle_z - cradle_z_top)^2)`; `cradle_z_front=axle_z - sqrt(cradle_r^2 - (axle_y - clevis_y_front)^2)`; `left_ear_blend_y=0.122 mm`; `left_ear_blend_z=axle_z - sqrt(cradle_r^2 - (clevis_y_back + left_ear_blend_y - axle_y)^2)`; `tab_drop_y2=33.625 mm`; `tab_drop_y1=tab_drop_y2 - (tongue_t - rear_cut_z_lo)`; `slot_r=slot_w / 2`; `d8=washer_od`; `d11=washer_od`; `d14=axle_bore_d`; `d17=washer_id`; `d26=pivot_d`
- **`cad/parametric/optional/Bowden_Knob.sc`** (`173 KB`, `34` total / `34` user params):
  - Params: `origin_x=78.022125 mm`; `origin_y=40.235565 mm`; `knob_od=15.00 mm`; `knob_h=6.00 mm`; `chamfer=0.50 mm`; `hub_od=9.50 mm`; `total_h=9.00 mm`; `flute_d=1.00 mm`; `cbore_d=6.50 mm`; `cbore_h=5.20 mm`; `bore_d=3.30 mm`; `nut_floor_z=6.60 mm`; `nut_af=5.40 mm`; `knob_r=knob_od / 2`; `hub_r=hub_od / 2`; `cbore_r=cbore_d / 2`; `bore_r=bore_d / 2`; `nut_r=nut_af / sqrt(3)`; `nut_half_r=nut_r / 2`; `nut_half_af=nut_af / 2`; `flute_c30=knob_r * sqrt(3) / 2`; `flute_s30=knob_r / 2`; `d6=flute_d`; `d7=flute_d`; `d8=flute_d`; `d9=flute_d`; `d10=flute_d`; `d11=flute_d`; `d12=flute_d`; `d13=flute_d`; `d14=flute_d`; `d15=flute_d`; `d16=flute_d`; `d17=flute_d`
- **`cad/parametric/optional/Bowden_Motor_v1.1.sc`** (`339 KB`, `77` total / `77` user params):
  - Params: `origin_x=100.00 mm`; `origin_y=102.50 mm`; `flange_w=62.00 mm`; `flange_t=5.00 mm`; `flange_h=15.00 mm`; `flange_corner_r=5.00 mm`; `m5_pitch=52.00 mm`; `m5_z=8.00 mm`; `m5_hole_d=5.30 mm`; `motor_plate_w=42.00 mm`; `base_t=6.00 mm`; `rear_step_t=3.40 mm`; `rear_corner_ch=5.00 mm`; `motor_pitch=31.00 mm`; `m3_hole_d=3.30 mm`; `pilot_d=22.30 mm`; `cutout_hw=6.854 mm`; `left_cutout_y_bend=12.00 mm`; `left_cutout_rear_x=-8.875 mm`; `housing_h=16.00 mm`; `fil_y=4.75 mm`; `fil_z=8.50 mm`; `coupler_bore_d=9.50 mm`; `coupler_depth=6.50 mm`; `ptfe_bore_d=4.40 mm`; `ptfe_x_in=6.70 mm`; `filament_bore_d=2.50 mm`; `front_fillet_r=4.00 mm`; `top_front_r=5.00 mm`; `right_y_back=18.50 mm`; `left_step_y=10.75 mm`; `left_ear_y=18.75 mm`; `left_ear_x_in=-12.60 mm`; `left_ear_inner_ch=2.12 mm`; `left_ramp_z0=5.40 mm`; `tension_x=10.62 mm`; `tension_nut_af=5.75 mm`; `tension_nut_t=2.75 mm`; `tension_nut_y1=13.95 mm`; `tension_nut_r=tension_nut_af / sqrt(3)`; `nose_tip_x=3.344 mm`; `nose_tip_y=2.881 mm`; `nose_mid_x=5.125 mm`; `nose_mid_y=6.625 mm`; `nose_front_x=17.22 mm`; `bottom_chamfer=0.40 mm`; `fhw=flange_w / 2`; `mhw=motor_plate_w / 2`; `y_flange_front=-mhw - flange_t`; `m5_x=m5_pitch / 2`; `mp=motor_pitch / 2`; `pilot_r=pilot_d / 2`; `cutout_arc_y=sqrt(pilot_r^2 - cutout_hw^2)`; `housing_y_front=-6.00 mm`; `housing_y_vert=housing_y_front + front_fillet_r`; `housing_y_top=housing_y_vert + top_front_r`; `right_bevel_x_top=13.22 mm`; `right_bevel_z_in=9.56 mm`; `nose_slope=2.10625`; `nose_hi_y0=17.50 mm`; `nose_hi_kz=2.08125`; `nose_lo_y0=-33.86 mm`; `nose_lo_kz=4.508`; `lower_nose_z0=2.00 mm`; `lower_nose_z1=7.00 mm`; `d34=filament_bore_d`; `d37=ptfe_bore_d`; `d40=ptfe_bore_d`; `d43=coupler_bore_d`; `d46=coupler_bore_d`; `d49=m5_hole_d`; `d50=m5_hole_d`; `d53=m3_hole_d`; `d54=m3_hole_d`; `d55=m3_hole_d`; `d56=m3_hole_d`; `d61=m3_hole_d`
- **`cad/parametric/optional/Dual_bushing_holder.sc`** (`48 KB`, `22` total / `22` user params):
  - Params: `od=15.00 mm`; `id=12.30 mm`; `length=40.00 mm`; `ear_t=2.00 mm`; `ear_span_x=29.00 mm`; `hole_x=11.25 mm`; `right_hole_pitch=30.50 mm`; `hole_d=3.30 mm`; `right_ear_flat_h=7.75 mm`; `left_ear_tip_h=3.50 mm`; `left_ear_root_h=23.00 mm`; `mid_z=length / 2`; `ear_x_max=ear_span_x / 2`; `ear_root_x=(od + id) / 4`; `left_slope=(left_ear_root_h - left_ear_tip_h) / (2 * (ear_x_max - od / 2))`; `left_root_hz=left_ear_tip_h / 2 + left_slope * (ear_x_max - ear_root_x)`; `right_root_z=right_ear_flat_h + (ear_x_max - ear_root_x)`; `d2=od`; `d7=id`; `d10=hole_d`; `d11=hole_d`; `d12=hole_d`
- **`cad/parametric/optional/E3D_sensor_mount_v1.2.sc`** (`53 KB`, `27` total / `27` user params):
  - Params: `probe_d=12.30 mm`; `collar_wall=2.00 mm`; `height=13.00 mm`; `tab_x_right=-0.50 mm`; `tab_t=5.00 mm`; `tab_y_max=23.00 mm`; `step_y=16.00 mm`; `step_w=2.00 mm`; `left_join_y=-1.48 mm`; `inner_fillet_r=1.00 mm`; `hole_y=19.25 mm`; `hole1_z=3.00 mm`; `hole2_z=10.35 mm`; `hole_d=3.30 mm`; `bottom_chamfer=0.50 mm`; `r_in=probe_d / 2`; `r_out=r_in + collar_wall`; `tab_x_left=tab_x_right - tab_t`; `gusset_x_left=tab_x_left - step_w`; `left_join_x=-sqrt(r_out^2 - left_join_y^2)`; `fil_cx=tab_x_right + inner_fillet_r`; `fil_cy=sqrt((r_out + inner_fillet_r)^2 - fil_cx^2)`; `fil_tx=fil_cx * r_out / (r_out + inner_fillet_r)`; `fil_ty=fil_cy * r_out / (r_out + inner_fillet_r)`; `d6=probe_d`; `d11=hole_d`; `d12=hole_d`
- **`cad/parametric/optional/Fan_Duct_v1.2.sc`** (`94 KB`, `39` total / `39` user params):
  - Params: `duct_w=19.00 mm`; `wall_t=0.70 mm`; `intake_y_max=17.50 mm`; `intake_h=14.80 mm`; `ramp_y_hi=7.50 mm`; `trunk_h=9.80 mm`; `nozzle_y0=-35.0054 mm`; `nozzle_h=11.80 mm`; `nozzle_ang=25 deg`; `nozzle_slot_w=2.60 mm`; `elbow_r=10.00 mm`; `bevel_dx=0.80 mm`; `bevel_dz=1.60 mm`; `ear_pitch_x=27.00 mm`; `ear_cy=-4.00 mm`; `ear_r=3.50 mm`; `ear_h=5.00 mm`; `ear_hole_d=3.00 mm`; `hole_chamfer=0.50 mm`; `dhw=duct_w / 2`; `ihw=dhw - wall_t`; `ramp_y_lo=ramp_y_hi - (intake_h - trunk_h)`; `ramp_in_dy=wall_t * (sqrt(2) - 1)`; `in_trunk_h=trunk_h - wall_t`; `in_intake_h=intake_h - wall_t`; `nozzle_outer_w=nozzle_slot_w + 2 * wall_t`; `y_out_front_top=nozzle_y0 - nozzle_h * tan(nozzle_ang)`; `y_in_front_top=y_out_front_top + wall_t / cos(nozzle_ang)`; `y_out_back_top=y_out_front_top + nozzle_outer_w / cos(nozzle_ang)`; `y_in_back_top=y_out_back_top - wall_t / cos(nozzle_ang)`; `y_out_back_trunk=y_out_back_top + (nozzle_h - trunk_h) * tan(nozzle_ang)`; `y_in_back_trunk=y_in_back_top + (nozzle_h - in_trunk_h) * tan(nozzle_ang)`; `elbow_cz=wall_t + elbow_r`; `elbow_cy=nozzle_y0 + wall_t / cos(nozzle_ang) - wall_t * tan(nozzle_ang) + elbow_r * tan((90 deg - nozzle_ang) / 2)`; `elbow_ty=elbow_cy - elbow_r * cos(nozzle_ang)`; `elbow_tz=elbow_cz - elbow_r * sin(nozzle_ang)`; `ear_cx=ear_pitch_x / 2`; `d14=ear_hole_d`; `d15=ear_hole_d`
- **`cad/parametric/optional/Spool_Axle_Clamp.sc`** (`142 KB`, `27` total / `27` user params):
  - Params: `plate_w=20.00 mm`; `plate_l=40.00 mm`; `base_t=5.00 mm`; `corner_r=3.00 mm`; `bottom_chamfer=0.50 mm`; `m5_pitch=29.00 mm`; `m5_hole_d=5.30 mm`; `axle_d=8.20 mm`; `collar_r_out=9.00 mm`; `axle_cz=9.00 mm`; `split_w=2.00 mm`; `jaw_t=3.00 mm`; `clamp_pitch_x=10.00 mm`; `clamp_bolt_z=15.50 mm`; `clamp_bolt_d=3.00 mm`; `pocket_w_x=6.00 mm`; `pocket_z_floor=12.50 mm`; `phw=plate_w / 2`; `phl=plate_l / 2`; `m5_y=m5_pitch / 2`; `clamp_x=clamp_pitch_x / 2`; `jaw_y_out=split_w / 2 + jaw_t`; `d10=axle_d`; `d19=clamp_bolt_d`; `d20=clamp_bolt_d`; `d23=m5_hole_d`; `d24=m5_hole_d`
- **`cad/parametric/optional/Y_EndStop.sc`** (`62 KB`, `17` total / `17` user params):
  - Params: `rod_d=7.90 mm`; `wall_t=2.00 mm`; `slot_gap=6.40 mm`; `plate_w=24.00 mm`; `ear_y_front=-5.50 mm`; `height=5.00 mm`; `switch_pitch=19.00 mm`; `hole_d=3.00 mm`; `r_in=rod_d / 2`; `r_out=r_in + wall_t`; `half_gap=slot_gap / 2`; `gap_y=-sqrt(r_in^2 - half_gap^2)`; `ear_y_back=ear_y_front + wall_t`; `half_w=plate_w / 2`; `hole_x=switch_pitch / 2`; `d4=hole_d`; `d5=hole_d`
- **`cad/parametric/optional/Z_EndStop_Adjust_v1.1.sc`** (`40 KB`, `30` total / `30` user params):
  - Params: `origin_x=-7.75 mm`; `origin_y=-10.25 mm`; `height=20.00 mm`; `flange_t=5.00 mm`; `flange_l=15.00 mm`; `total_w=20.00 mm`; `boss_w=8.00 mm`; `boss_d=8.00 mm`; `corner_ch=5.00 mm`; `bottom_bevel_h=5.00 mm`; `m5_hole_d=5.30 mm`; `m5_y_offset=10.00 mm`; `m5_z=10.00 mm`; `m3_hole_d=3.00 mm`; `m3_y_from_front=3.00 mm`; `m3_z=12.50 mm`; `nut_af=5.75 mm`; `nut_t=2.50 mm`; `x_max=origin_x + total_w`; `x_flange_in=origin_x + flange_t`; `x_boss_in=x_max - boss_w`; `y_front=origin_y - boss_d`; `y_web_back=origin_y + flange_t`; `y_max=origin_y + flange_l`; `m3_y=y_front + m3_y_from_front`; `nut_x1=x_boss_in + (boss_w - nut_t) / 2`; `nut_r=nut_af / sqrt(3)`; `nut_half_af=nut_af / 2`; `d6=m5_hole_d`; `d9=m3_hole_d`
- **`cad/parametric/optional/Z_EndStop_v1.2.sc`** (`131 KB`, `38` total / `38` user params):
  - Params: `plate_x_min=-35.00 mm`; `plate_x_max=5.00 mm`; `plate_w_y=16.00 mm`; `base_t=5.00 mm`; `corner_r=3.00 mm`; `bottom_chamfer=0.25 mm`; `z_rod_d=12.00 mm`; `collar_wall=5.00 mm`; `collar_cx=-6.00 mm`; `collar_cz=11.00 mm`; `collar_t_y=10.00 mm`; `split_w=3.00 mm`; `jaw_t=2.50 mm`; `clamp_bolt_d=3.00 mm`; `clamp_bolt_z=19.50 mm`; `clamp_pocket_w=5.75 mm`; `clamp_pocket_z=16.00 mm`; `switch_hole1_x=-33.00 mm`; `switch_hole_pitch=19.00 mm`; `switch_hole_y=6.00 mm`; `switch_hole_d=3.00 mm`; `pcb_rec_depth=2.00 mm`; `left_rec_x1=-31.00 mm`; `left_rec_x2=-16.00 mm`; `left_rec_w_y=4.00 mm`; `right_rec_x1=-10.50 mm`; `right_rec_x2=-5.50 mm`; `right_rec_w_y=12.00 mm`; `y_min=-plate_w_y / 2`; `y_max=plate_w_y / 2`; `r_out=z_rod_d / 2 + collar_wall`; `collar_cy=y_min + collar_t_y / 2`; `jaw_out_dx=split_w / 2 + jaw_t`; `switch_hole2_x=switch_hole1_x + switch_hole_pitch`; `d8=z_rod_d`; `d15=clamp_bolt_d`; `d18=switch_hole_d`; `d19=switch_hole_d`
- **`cad/retrofits/z_bushing/HyperCube_Z_Carriage_Printed_Bushing.sc`** (`202 KB`, `24` total / `24` user params):
  - Params: `rod_d=12 mm`; `radial_clr=0.250`; `n_teeth=12`; `tooth_w=1.80 mm`; `tooth_depth=1.60 mm`; `chamfer_top=0.80 mm`; `relief_bot_h=7.0 mm`; `relief_bot_r=0.22 mm`; `carriage_L=45 mm`; `rod_offset=12 mm`; `barrel_wall=2.8 mm`; `mount_pitch=32 mm`; `mount_hole_d=5.4 mm`; `flange_t=5.0 mm`; `ear_end_margin=5.5 mm`; `edge_chamfer=1.0 mm`; `inner_chamfer=0.6 mm`; `bore_d=rod_d + 2 * radial_clr`; `r_in=bore_d / 2`; `r_out=r_in + tooth_depth`; `barrel_half_w=r_out + barrel_wall`; `crown_chamfer=0.52 * barrel_half_w`; `ear_half_w=mount_pitch / 2 + ear_end_margin`; `d1=2 * r_out`
- **`cad/retrofits/z_bushing/HyperCube_Z_Bushing_Fit_Test_Ring.sc`** (`193 KB`, `16` total / `16` user params):
  - Params: `rod_d=12 mm`; `radial_clr=0.260 mm`; `n_teeth=12`; `tooth_w=1.80 mm`; `tooth_depth=1.60 mm`; `chamfer_top=0.80 mm`; `ring_H=10 mm`; `rod_offset=12 mm`; `barrel_wall=2.8 mm`; `label_depth=0.6 mm`; `bore_d=rod_d + 2 * radial_clr`; `r_in=bore_d / 2`; `r_out=r_in + tooth_depth`; `barrel_half_w=r_out + barrel_wall`; `crown_chamfer=0.52 * barrel_half_w`; `d1=2 * r_out`
- **`cad/as_built/printed_parts/Z_Endstop_Holder_APPROX.sc`** (`100 KB`, `23` total / `23` user params):
  - Params: `rod_d=12 mm`; `rod_clearance=0.10 mm`; `switch_w=13.20 mm`; `switch_d=6.20 mm`; `switch_h=6.00 mm`; `part_height=14.00 mm`; `rod_to_switch_wall=0.50 mm`; `back_wall=2.25 mm`; `clip_wall=3.95 mm`; `jaw_lead_in=1.20 mm`; `front_r=3.00 mm`; `back_chamfer=2.00 mm`; `wire_cav_w=11.00 mm`; `pin_slot_w=12.00 mm`; `slit_w=2.00 mm`; `rod_r=(rod_d + rod_clearance) / 2`; `clip_open=rod_d * 0.90`; `y_clip_lip=-sqrt(rod_r * rod_r - (clip_open / 2) * (clip_open / 2))`; `jaw_y=y_clip_lip - jaw_lead_in`; `body_w=rod_d + rod_clearance + 2 * clip_wall`; `y_pocket_front=rod_r + rod_to_switch_wall`; `y_pocket_back=y_pocket_front + switch_d`; `y_back=y_pocket_back + back_wall`

### G. Multi-Config Parts Table, Known Legacy Design Flaws, Open `EST` Measurements & Reforged Notes

**Exact Configuration Overrides on the 5 Unified Multi-Config `.sc` Parts:**
- `cad/parametric/XY_Joiner.sc`:
  - `Joiner_8mm_AsBuilt` (id `63`): `x_rod_bore_d = 8.30 mm`, `slit_x_in = 2.00 mm`, `belt_plane_gap = 13.00 mm` (legacy pocket geometry)
  - `Joiner_10mm_AsBuilt` (id `64`): `x_rod_bore_d = 10.30 mm`, `slit_x_in = 2.50 mm`, `belt_plane_gap = 13.00 mm`
  - `Joiner_8mm_Reforged` (id `65`): `x_rod_bore_d = 8.30 mm`, `slit_x_in = 2.00 mm`, `belt_plane_gap = 14.00 mm` (matches `XY_Idler` `14.00 mm` gap + widened idler pocket to clear `F623ZZ` flange graze)
- `cad/parametric/Z_Carriage_v1.1.sc`:
  - `As_Built_STL` (id `13`): `clamp_y_asym = -0.125 mm` (preserves `0.25 mm` legacy STL asymmetry)
  - `Reforged_Symmetric` (id `14`): `clamp_y_asym = 0.000 mm`
- `cad/parametric/Y_Shaft_Clamp.sc`:
  - `Standard` (id `17`): `ear_r_len = 17.00 mm`, `m5_r_x = 11.25 mm`, `ear_r_h = 5.00 mm`
  - `Left_Motor` (id `18`): `ear_r_len = 23.25 mm`, `m5_r_x = 18.50 mm`, `ear_r_h = 2.00 mm`
- `cad/parametric/XY_Motor_Mount.sc`:
  - `Left` (id `26`): `hand_sign = 1`, `front_gusset_x = 5.00 mm` (includes left-side tab/notches/clamp pocket)
  - `Right` (id `27`): `hand_sign = -1`, `front_gusset_x = 3.50 mm` (left-only features suppressed — **non-mirror**!)
- `cad/parametric/Rod_Endstop_Holder.sc`:
  - `EndStopNano_8mm` (id `19`): `rod_d = 8.00 mm`, `clip_open_ratio = 0.8335`, `rod_to_switch_wall = 1.50 mm`, `z_shift = 0.00 mm`
  - `EndStopNano_10mm` (id `20`): `rod_d = 10.00 mm`, `clip_open_ratio = 0.90`, `rod_to_switch_wall = 0.50 mm`, `z_shift = 0.00 mm`
  - `Z_Endstop_12mm` (id `21`): `rod_d = 12.00 mm`, `clip_open_ratio = 0.90`, `rod_to_switch_wall = 0.50 mm`, `z_shift = 7.00 mm`

**Known Legacy Design Flaws, Open `EST` Measurements & Exclusions:**
1. **`XY_Joiner` vs `XY_Idler` belt-plane delta (`1.00 mm`) & `F623ZZ` flange graze (`0.707 mm³` × 4):** Preserved in `XY_Joiner.sc` row `Joiner_8mm_AsBuilt` (`belt_plane_gap = 13.00 mm` vs `XY_Idler`'s `14.00 mm`); solved in row `Joiner_8mm_Reforged` (`belt_plane_gap = 14.00 mm` + widened idler clearance).
2. **`Z_Carriage_v1.1` `0.25 mm` clamp asymmetry:** Preserved in `Z_Carriage_v1.1.sc` row `As_Built_STL` (`clamp_y_asym = -0.125 mm`); symmetric fix ready in row `Reforged_Symmetric` (`0.000 mm`).
3. **`Bowden_Motor_v1.1.sc`:** Repaired from non-watertight 4-shell overlapping STL (`4` nm edges, `15,220.6 mm³` double-counted sum) into 1 watertight closed solid (`14,389.1 mm³`) with configurable `coupler_bore_d = 9.50 mm` smooth bores.
4. **Open physical (`EST`) measurements needing verification on the real printer before locking Reforged geometry:**
   - Front 2020 rail inner face (`Y = 20 mm`) to heated bed front edge (`35.75 mm EST`; likely `~23 mm`).
   - Heated bed actual outer dimensions (`200 × 200 × 3 mm EST` vs standard MK3 `214 × 214 mm` outer / `200 × 200 mm` printable).
   - Bed vertical stack height above bed 2020 rail center (`+25.0 mm EST` = 10 mm rail half + 12 mm spring + 3 mm bed).
   - T8 leadscrew cut length (`300 mm EST`), X smooth rod cut length (`358 mm EST`), bare frame outer width (`380 mm` Option A vs `340 mm`), extruder/RAMPS Z heights on rear-right column.
5. **Known excluded/unchecked hardware models (do NOT move parts to hide conflicts):**
   - `cad/hardware/vitamins/ramps14.sc` (`438` bodies / `166` open shells — always emits pre-existing SMLib `Arduino-Mega` repair warnings during `config.rebuild_all`; exclude from automated boolean interference checks).
   - Pair `Z_Nut_Mount:1 ↔ Z_T8_Brass_Nut:1` (`Fillet2`) stalls SMLib boolean checks (>240 s); exclude during automated interference runs.

### H. SolidCraft 0.78.0 Operational Gotchas for Future Agents
- **Multi-project safety:** User actively works on a separate **`JXY2-300`** SolidCraft project — prefer headless `solidcraft-cli` (or `new_tab: true` with explicit `document_id`).
- **Plugin approvals:** Always pass **`--keep-plugin-approvals`** when running `solidcraft-cli` against `cad/assembly/HyperCube_AsBuilt.sc` (uses `techsquid-extrusions`).
- **ZIP compression:** Always save `.sc` via `file.save` inside JSON scripts — NEVER `solidcraft-cli run --out foo.sc` (writes ~10× bloated uncompressed JSON).
- **PowerShell 5.1 BOM trap:** `Set-Content -Encoding UTF8` writes a UTF-8 BOM (`\xef\xbb\xbf`) that breaks `solidcraft-cli`'s JSON parser (`expected value at line 1 column 1`), and overwriting an existing BOM file via editor tools can preserve the BOM. Always write JSON scripts cleanly via Python `open(..., 'w', encoding='utf-8')`.
- **`component.relink` + `cable_routes`:** Relinking any `.sc` file that hosts a cable/belt anchor breaks its `sources` fingerprint (`Cable1`–`Cable8`). Always snapshot exact world anchors via `route.list` BEFORE relinking, then restore via `route.edit` after relinking.
- **Unitless parameters & rotations:** `parameters.add` defaults bare numbers to `mm` unless `"unit": ""` is set; rotation matrices must use full 16-digit trig precision (`|R^T R - I| < 1e-9`).
- **Raw vendor CAD units:** `mcmaster/6627T67_Stepper Motor.STEP` = inches; `RAMPs14.stp` = meters.
- **Context log rule:** `docs/agent_context/Mandrel_Context.md` is strictly **append-only** (never edit, delete, or reorder prior entries).


---

## Addendum — 2027-01-01 — Replace `E3D_V6_APPROX` with `e3d_v6_hotend.sc`

- **Active replacement:** Component `225` in `cad/assembly/HyperCube_AsBuilt.sc` was relinked from `../hardware/vitamins/e3d_v6_hotend_APPROX.sc` to `../hardware/vitamins/e3d_v6_hotend.sc` and renamed `E3D_V6_APPROX` → `E3D_V6`. Legacy `cad/hardware/vitamins/e3d_v6_hotend_APPROX.sc` and `fan_3010_APPROX.sc` remain untouched on disk.
- **Source selected:** Built from `references/e3d v6 (SolidCraft)/e3d v6.sc` (`309 KB`, STEP-converted, `7` closed watertight solids: 11-fin heatsink, heatbreak, heater block, 0.4 mm nozzle, contoured blue clip-on fan shroud, 3010 fan frame, 7-blade impeller) per user follow-up requesting the more complete assembly with shroud and fan.
  - **Licence flag:** `references/e3d v6/` contains no licence document (**`UNKNOWN` — verify upstream source before public redistribution**).
  - **CC0-1.0 fallback preserved:** All 4 EA3D Printables `#301726` `.sc` parts (`V6-175-SINK`, `V6-175-BREAK`, `V6-BLOCK`, `V6-NOZZLE-175-035`) were audited, cleared of stale SolidWorks face colors, and kept in `cad/hardware/vitamins/e3d_v6/` with `NOTICE.md`. (All 4 carry `56` total `SmBrep::Test #59/#82` edge-tolerance warnings vs. `0` on the 4 hotend solids and `8` minor edge warnings on `Fillet2` shroud in `e3d v6.sc`.)
- **Duplicate fan suppressed:** Occurrence `229` (`Fan_3010_APPROX:1`) is suppressed in both `As_Built` and `Redesigned_Z_Bushing` via new config column `suppress_occurrence:229 = true` (non-destructive, reversible).
- **Exact datums, orientation & added `APPROX` top cap:**
  - `e3d_v6_hotend.sc` (`724 KB`, `9` closed solids, `open_bodies_skipped = 0`), placed at parent `205` local `[0.0, 124.75, 282.3]` (world `[190.0, 124.75, 282.3]`).
  - Groove mount top (`Revolve1 (e3d heatsink)`): local `Z = +6.000 mm` / world `Z = 288.300 mm` (**`0.000 mm`** delta vs. `E3D_V6_APPROX`).
  - `Bowden_Collet_APPROX` (brass `Ø10 × 8 mm`) + `Bowden_Collet_Clip_APPROX` (black `Ø8 × 3 mm`): local `Z = +6.0..+17.0 mm` / world top **`Z = 299.300 mm`** (**`0.000 mm`** delta vs. `E3D_V6_APPROX`; seats `Bowden_PTFE_Tube` anchor `[4]` at `300.2 mm`).
  - **Heater block orientation** (matched to `references/photos/my_printer/WhatsApp Image 2026-12-29 at 9.29.24 PM.jpeg`): clamp slot faces `-Y` (front); heater bore + thermistor hole + M3 grub screw face `+X` (right, toward RAMPS/extruder). Note: `Cable_Hotend_Harness` (route `320`) currently drops along carriage local `X = -18.0 mm` (opposite side from the photo) and was left untouched per scope.
  - **Nozzle tip (`0.4 mm` brass):** local `Z = -55.300 mm` / world **`Z = 227.000 mm`** (**`-1.100 mm`** delta vs. legacy `228.100 mm`; note for `Z_Endstop_Holder_APPROX` when homing physically).
  - **Heater cartridge & thermistor leads:** omitted (not in upstream CAD).
- **Verification (`solidcraft-cli 0.79.0`, `--keep-plugin-approvals`, saved via `file.save` compact):**
  - `cad/assembly/HyperCube_AsBuilt.sc`: `15,129,870` bytes (`14.43 MB`, `+0.80 MB` vs. `13.63 MB`).
  - `component.links`: **`49/49` found, `0` missing, `0` absolute paths** (`link[225].path = ../hardware/vitamins/e3d_v6_hotend.sc`).
  - `config.rebuild_all`: **`failed = 0`**, `warned = 2` on both `As_Built` and `Redesigned_Z_Bushing` (pre-existing `RAMPS_14_Mega` + `e3d v6` `Fillet2` edge-tolerance warning only).
  - `route.list` (`380 mm`): **`8` routes, `55` anchors, `0` broken** (all anchors on routes `316` & `320` attach to comp `205` and remained intact).
  - Parametric flex test (`frame_w = 380 → 400 mm`, read-only): **`0` broken anchors**; all `6` right-side belt anchors shifted **`+20.000 mm`** in `+X`.
  - Targeted interference (`E3D_V6` 9 bodies vs. `E3D_mount_v1.1`, `E3D_clamp`, `Fan_5015_APPROX`, `X_Carriage_v1.2`, `Bed_Plate_MK3_EST`): `7` candidate pairs (`4` cleared, `3` boolean-tested), **`0` interferences, `0` unchecked** (`203 ms` boolean time).
  - GPU verification snapshots saved in `cad/assembly/screenshots/`: `08_e3d_v6_front.png`, `08_e3d_v6_side.png` (`+X` heater/thermistor side), `08_e3d_v6_iso.png`, `08_e3d_v6_bottom_nozzle.png` (bed hidden), `08_e3d_v6_asbuilt_iso.png`.
- **Viewer/STEP note:** Per `.sc`-first policy, large `.step` exports were **not** regenerated; re-exporting any website `.glb.gz` viewer snapshot can be done next if desired.

- **Attribution update (2027-01-01):** User confirmed `references/e3d v6/` comes from GrabCAD Community Library — [E3D V6 Hotend](https://grabcad.com/library/e3d-v6-hotend-3/details?folder_id=3904724) (open-source community CAD intended for reuse in other assemblies; E3D V6 itself is open source). Attribution updated in `cad/hardware/vitamins/e3d_v6/NOTICE.md`, `manifest/parts.yaml`, and `cad/assembly/README_APPROX_AND_OPEN.md`.
