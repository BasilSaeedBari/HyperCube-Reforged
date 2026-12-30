# Datum_Context.md — Complete Reverse-Engineering & CAD Session Dump

**Agent Name:** `Datum`  
**Date Written:** 2026-12-30  
**Project Root:** `D:\NextCloud\Documents\Jiddat3D\3DPrinting\HyperCubePartsRedesign`  
**Purpose:** Full memory/context snapshot before workspace restructuring or context compaction. Covers everything Datum inspected, measured, deduced, built, rendered, documented, and noticed during this session — zero omissions, zero fabricated values.

> [!NOTE]
> Read-only discipline was strictly maintained on all source folders (`Original/`, `CAD/`, `Images/`, `Reference/`, `Inspiration/`, `Printed/`, root `.sc`/`.step`/`.stl`). All files Datum created live under `Documentation/`, except this `Datum_Context.md` snapshot placed at the project root alongside `Vektor_Context.md`, `Caliper_Context.md`, and `Ledger_Context.md`.

---

## 1. Mission Evolution Across the Session

1. **Initial brief** (`C:\Users\Basil Saeed Bari\Downloads\Agent brief HyperCube redesign CAD documentation.md`): Reverse-engineer the redesigned HyperCube 3D printer read-only into `Documentation/` (`README.md`, `Assembly.md`, `Parts/<ID>.md`, `assembly.yaml`, `BOM.csv`, `OpenQuestions.md`, `Verification.md`, `scripts/`). Rule: stop after Phases 1 & 2 and present parts list + open questions. Use tags: `CAD`, `STL`, `DIM`, `STD`, `EST`, `UNKNOWN`.
2. **Phase 1 & 2 completed:** Indexed 166 initial files, viewed all 83 images (including contact sheets of all 27 hex-named Thingiverse STL preview PNGs and 25 named JPG/PNGs), checked MD5 hashes across 159 hashed files (0 exact binary duplicates), identified unique parts, flagged conflicts, and stopped for review.
3. **User supplied `CAD/` and `Original/` paths:** Proceeded through Phases 3–7 — measured all 27 `Original/` STLs + root `HyperCube_Z_Carriage_Printed_Bushing.stl` + `stl/`, `stl/L45/`, `stl/fit_test/` variants + all 14 `CAD/` STEP/`.sc` files + root `.sc`/`.step` files. Generated `Documentation/` deliverables (`assembly.yaml`, `BOM.csv`, 28 `Parts/<ID>.md`, `README.md`, `Assembly.md`, `OpenQuestions.md`, `Verification.md`, 7 scripts, renders).
4. **User supplied Tech2C HyperCube BOM (X200 × Y200 × Z155, links ignored):** Integrated cut list, rods, bearings, electronics, fastener packs, and print settings into `BOM.csv` (85 rows), `assembly.yaml`, `Assembly.md`, `README.md`, `OpenQuestions.md`, and schematic render.
5. **Goal pivot — As-Built Parametric CAD Assembly:** User asked for a parametric CAD assembly of **MY printer as built** (not treating the X200×Y200×Z155 BOM as fact; use photos + user measurements, tag anything else `EST`/`APPROX`), exported via `build123d` to named **STEP** + script, fixing butt-joint frame geometry and the `35.75` vs `38.50 mm` Z-rod/leadscrew mismatch, keeping parts separate/named, including brackets/enclosures/LCD/PSU/belts/wiring, rendering photo-matched comparison views, and asking ≤10 measurements.
   - Installed `build123d 0.15.0` (+ `nanocct`, `trimesh`, `scipy`, `matplotlib`, `pyyaml`) in **Python 3.13.17** (`py -3.13`). (Python 3.15.2 is default `python.exe` and has `numpy 2.6.0`, `trimesh 5.2.6`, `matplotlib 3.11.2`, `scipy 1.18.1`, `pyyaml 6.0.5`, `PIL`.)
   - Built `Documentation/scripts/build_as_built_cad.py` and exported `Documentation/cad/hypercube_as_built.step` + `hypercube_as_built.glb` + `compare_sheet_1.png`, `compare_sheet_2.png`, `cad_overview_as_built.png`.
6. **User uploaded 5 STLs + Mean Well SE-450 PDF + extruder identity:**
   - `3-way-2020.stl`
   - `2020_Extruder_Motor_Mount.stl` + identified extruder as **Metal Improved Extruder Feed Kit MK8 for Creality Ender 3 / Ender 5 / CR-10S**
   - `RAMPS_mount.stl`
   - `RepRapDiscount_Smart_Controller_mount.stl`
   - `EndStopNano_8mm.stl`
   - **Mean Well SE-450** series datasheet PDF (`SE-450-SPEC`)
   - Archived all 5 STLs to `Documentation/cad/sources/`, updated `build_as_built_cad.py`, rebuilt STEP/GLB (**95 named bodies, 3.18 MB STEP**), re-rendered comparisons, updated `assembly.yaml`, `BOM.csv`, `OpenQuestions.md`.
7. **User uploaded bed corner bracket STL (reference only) + confirmed Y bearing:**
   - `2020-extrusion-corner-bracket-guides-rotated_M4.stl` (reference only)
   - Confirmed Y bearing is **`LM8LUU` (8 × 15 × 45 mm)** — added hollow parametric B-Rep solids (`HW-LM8LUU_L/R`) protruding 2.50 mm each end past the 40 mm `XY_Joiner` cradle. Rebuilt STEP (**97 named parts, 3.20 MB**), GLB (**577 KB**).
8. **User confirmed X/Y rod size & Z leadscrew:**
   - **8 mm smooth rods on BOTH X and Y** (not 10 mm!).
   - **T8 leadscrew: 2 mm pitch × 4 starts (`8 mm/rev` lead = `T8×8`)**.
   - Updated `build_as_built_cad.py`, `assembly.yaml`, `BOM.csv`, `OpenQuestions.md`, rebuilt STEP/GLB.
9. **Reference analysis of Printrbot Play (model 1505):** Dissected `Reference/play-complete.sc` (`16.1 MB`, `solidcraft/102`) read-only and wrote `Documentation/PlayReferenceAnalysis.md` + `Documentation/data/play_reference_analysis.json`.
10. **Z-bushing fit guidance for 8 mm/s Z:** Advised slightly loose zero-drag sliding fit (`~12.10–12.14 mm` *actual* bore; bump CAD `12.48 → 12.52–12.55 mm`), explaining gravity preload, stick-slip, rod bow/seam alignment, PTFE/silicone lube, and `L63` vs `L45` tilt resistance.
11. **Final check before this dump spotted newly added files in workspace** (not yet integrated into `assembly.yaml` / `build_as_built_cad.py`):
    - `Documentation/cad/sources/XY_Joiner_8mm_v1.1.stl` (13,000 tris, watertight, `23,686.4 mm³`, `40.0 × 68.0 × 39.0 mm`, `min=[-20, -34, -2.25]`, `max=[20, 34, 36.75]`) — the 8 mm X-rod variant of `XY_Joiner`!
    - `Documentation/cad/sources/enstopmicroswitch12mm.scad` (parametric smooth-rod microswitch endstop holder, `rod_d = 10` [8, 10, 12], `rod_clearance = 0.10`, `switch_w = 13.20`, `switch_d = 6.20`, `switch_h = 6.00`, `part_height = 14.00`, `$fn = 64`)
    - `CAD/2020-extrusion-corner-bracket-guides-rotated_M4.stl` (20,184 B)
    - `CAD/6485K23_Ball Rotary and Linear Bearing.STEP` (1,372,586 B)
    - `CAD_Assembly/` (directory with `HyperCube_AsBuilt.sc` 40.2 MB, `HyperCube_AsBuilt.step` 142.9 MB, `HyperCube_Redesigned_Z_Bushing.step` 137.6 MB, `README_APPROX_AND_OPEN.md`, `printed_parts/`, `vitamins/`, `screenshots/` — created outside Datum's session at 12/30/2026)
    - `stl/HyperCube_Z_Carriage_12mm_L45_bore_12.48mm.stl` (883,984 B) & `12.50mm.stl` (950,284 B)
    - `3mf/Fit_Test_Ring_52_55mm.3mf`, `3mf/ZCarriage_12mm_L45_.48mm.3mf`, `3mf/Z_Carriage_12mm_L45_bore_48mm.3mf`, `3mf/Z_Carriage_12mm_L45_bore_50mm.3mf`
    - Note: root `HyperCube_Z_Carriage_Printed_Bushing.stl` was no longer in the root listing on 12/30/2026 (only `.sc`, `.sc.bak`, `.step`, `_iso.png` remained at root, updated 12/30/2026 22:54).

---

## 2. Coordinate System & Core Conventions

Global right-handed coordinate system (mm):
- **Origin `[0, 0, 0]`:** Outer bottom front-left corner of the 2020 aluminum frame (rail faces, excluding the 5 mm outer wrap of `3-way-2020.stl`).
- **`+X`:** Right
- **`+Y`:** Toward the back (Z smooth rods, T8 leadscrew, XY idlers, RAMPS, Bowden extruder are at rear)
- **`+Z`:** Up

Tags: `CAD` (from `.step`/`.sc` `document.json`), `STL` (computed from mesh), `DIM` (from user/datasheet/`Configuration.h`), `STD` (standard part spec), `EST` (estimated from photo or reference BOM), `APPROX` (simplified stand-in solid), `REF` (reference only), `UNKNOWN` (not yet known).

---

## 3. All Confirmed User Facts vs. Unconfirmed `EST` Values

### Confirmed by User (`DIM` / uploaded files)
| Item | Confirmed Spec | Source |
| --- | --- | --- |
| X smooth rods | **8.0 mm OD** (same as Y, NOT 10 mm) | User message 12/29 23:05 |
| Y smooth rods | **8.0 mm OD** | User message 12/29 23:05 + `Y_Shaft_Clamp` `8.20 mm` bore |
| Y linear bearings | **`LM8LUU`** (`8 mm ID × 15 mm OD × 45 mm L`) | User message 12/29 23:02 |
| Z smooth rods | **12.0 mm OD** | `Z-003` CAD + `Z_Shaft_Clamp` `12.30 mm` bore + photos |
| Z leadscrew | **T8, 2 mm pitch, 4 starts (`8 mm/rev` lead = `T8×8`)** | User message 12/29 23:05 (matches `Configuration.h` `400 steps/mm`) |
| Outer corner brackets (×8) | **`3-way-2020.stl`** (`55.00 × 55.00 × 55.00 mm`, 5 mm outer wrap wall, `43.2 cm³`) | Uploaded STL (watertight, 1,000 tris) |
| Extruder mount (pink) | **`2020_Extruder_Motor_Mount.stl`** (`86.00 × 41.00 × 45.00 mm`, `11.8 cm³`) | Uploaded STL (watertight, 6,908 tris) |
| Extruder mechanism | **Metal Improved Extruder Feed Kit MK8** (Creality Ender 3 / Ender 5 / CR-10S) | User message 12/29 22:29 |
| Electronics mount (pink) | **`RAMPS_mount.stl`** (`62.30 × 116.00 × 20.50 mm`, `20.3 cm³`) | Uploaded STL (watertight, 4,980 tris) |
| LCD2004 brackets (×2) | **`RepRapDiscount_Smart_Controller_mount.stl`** (`25.66 × 79.57 × 10.00 mm`, `5.6 cm³`) | Uploaded STL (watertight, 2,302 tris) |
| 8 mm endstop clip | **`EndStopNano_8mm.stl`** (`18.00 × 17.50 × 14.00 mm`, `2.4 cm³`) | Uploaded STL (watertight, 2,160 tris) |
| Bed corner brackets (×2, **REF only**) | **`2020-extrusion-corner-bracket-guides-rotated_M4.stl`** (`25.46 × 18.00 × 16.61 mm`, `2.76 cm³`, 402 tris) | Uploaded STL (watertight) |
| Power supply (PSU) | **Mean Well `SE-450-12`** (`450W`, `12V`, `37.5A`, Case 986A, **`225 × 124 × 50 mm` ±1 mm**; `8× M4` side holes `160 × 25 mm`, `4× M4` bottom `150 × 50 mm`, forced-air fan) | Uploaded `SE-450-SPEC` PDF (2024-09-30) |

### Still `EST` / `UNKNOWN` (Need Physical Measurement on User's Printer)
1. **Outer 2020 frame W × D × H** (rail-to-rail, excluding 5 mm `3-way-2020` wrap). Current `EST`: `340 × 343 × 350 mm` (butt-joint: 4× `350` Z columns, 4× `300` X rails, 4× `303` Y rails).
2. **Z smooth rod cut length.** Current `EST`: `400 mm` (consistent with protrusion above top rail in `Images/MyOwn/9.29.16 PM (1).jpeg`).
3. **Bed 2020 rails** (2 side-arm lengths + 1 cross-rail length) & **bed plate W × D**. Current `EST`: `265 mm` side arms, `135 mm` cross-rail (Tech2C BOM had `2× 285` + `1× 135`), `200 × 200 mm` bed plate.
4. **X & Y smooth rod cut lengths** (both confirmed 8 mm OD). Current `EST`: X `300 mm` (Tech2C BOM had `360`), Y `303 mm` (Tech2C BOM had `300`).
5. **T8 leadscrew cut length.** Current `EST`: `300 mm`.
6. **Physical Z setback check:** Rear frame inner face → bed side-rail rear face (`STL`: `35.75 mm`) and → bed cross-rail rear face (`STL`: `38.50 mm`).
7. **Belt-to-belt vertical Z gap** at `XY-003` (`14.00 mm` STL) vs. `XY-004` (`13.00 mm` STL) — `1.00 mm` delta.
8. **Left XY motor (`XY-001`) rear cylindrical cap** height & identity (`Images/MyOwn/9.29.17 PM.jpeg`; modeled as `12 mm` brass cylinder `APPROX`).
9. **Hotend heatsink fan size** (`CAD/4020fan.STEP` is `40×40×20 mm`; `9.29.24 PM.jpeg` looks ~30–40 mm square).
10. **GT2 pulley grub screw thread** (`CAD/GT2.sc` says `grub_d = 4 mm`; standard pulleys usually use `M3`).
11. **User's actual Marlin firmware** (`Original/Configuration.h` is Tech2C's `BOARD_BIGTREE_SKR_V1_3` upgrade, NOT RAMPS 1.4/1.6!).
12. **Cut GT2 belt lengths** (upper green loop & lower black loop; BOM gives 5 m roll).

---

## 4. Exact Visual Findings from Photos (`Images/MyOwn/`, 10 photos)

Printer color scheme: **silver anodized 2020** frame, **white**, **olive-green**, and **pink** printed parts.
- **`9.29.15 PM.jpeg`:** White `XY_Joiner` + olive-green `XY_Clamp` + white `EndStopNano`/Y-endstop clip. **Upper belt is GREEN, lower belt is BLACK.** Pink RAMPS case in background left.
- **`9.29.15 PM (1).jpeg`:** Upper corner w/ white `3-way-2020` bracket, white `Y_Shaft_Clamp`, olive-green `XY_Idler`, **pink `2020_Extruder_Motor_Mount`** + NEMA 17 + brass PC4-01 + white PTFE tube + pink `RAMPS_mount` case.
- **`9.29.16 PM.jpeg`:** White `3-way-2020` corner bracket marked `"L"` / `"Z"` in blue marker, butt-jointed 2020 rails (wrap sits 5 mm outside rail faces), olive-green `XY_Idler` behind.
- **`9.29.16 PM (1).jpeg`:** Rear-left view: **blue RAMPS 1.4 / Arduino Mega PCB** (green/blue screw terminals, heatsinks) inside pink `RAMPS_mount`, olive-green `Z_Shaft_Clamp` on top rail, **12 mm Z rod sticking ~50–70 mm up above top rail**.
- **`9.29.16 PM (2).jpeg`:** Left olive-green `Z_Carriage_v1.1` **held onto bearing with white zip-ties** (no M3 clamp bolts), small white block on rod above carriage, **bed 2020 extrusion** meeting carriage with a **silver hammer T-nut visible in open cut end**, white bed-frame corner bracket beside it.
- **`9.29.17 PM.jpeg`:** Front-left olive-green **`XY_Motor_left`** + NEMA 17 with **round cylindrical brass/metal rear cap/damper/encoder** + 20T GT2 pulley + **UPPER GREEN belt** going to white `XY_Joiner`.
- **`9.29.17 PM (1).jpeg`:** Right olive-green `Z_Carriage_v1.1` + 2× `Z_Carriage_clamp_v1.1` **zip-tied** around a single **shiny steel `LM12LUU` (57 mm, no seam!)** on 12 mm Z rod; T8 leadscrew visible behind/right; **silver Mean Well SE-450 PSU** on side rail.
- **`9.29.17 PM (2).jpeg`:** Olive-green `XY_Idler` w/ 2× stacked **flanged `F623ZZ`** bearings + **GREEN belt on upper slot**, white `Y_Shaft_Clamp`, white `3-way-2020` above, olive-green `Z_Shaft_Clamp`.
- **`9.29.20 PM.jpeg`:** Front-right olive-green **`XY_Motor_right`** driving **LOWER BLACK belt**, white `3-way-2020` marked `"X"`/`"Z"`, white Y endstop behind, **red RepRapDiscount LCD2004** at bottom.
- **`9.29.24 PM.jpeg`:** Front hotend: olive-green `X_Carriage_v1.2`, white `E3D_mount_v1.1`, white `E3D_clamp`, E3D V6 (blue-hub heatsink fan, heater block, red heater wires), 5015 radial blower above, white PTFE tube. **No inductive probe (`HE-003`) and no fan duct (`HE-004`) installed.**

---

## 5. Key Measured Geometry (`STL` & `CAD` — mm, to 0.01 mm)

### Critical Geometry Fixes Solved
1. **Butt-joint 2020 frame (zero overlap, zero gap):**
   - 4 vertical columns (`FRM-001..004`): full height `frame_h` (`350 mm EST`)
   - 4 X rails (`FRM-X1..4`): `frame_w - 40` (`300 mm EST`), butt into column inner X faces
   - 4 Y rails (`FRM-Y1..4`): `frame_d - 40` (`303 mm EST`), butt into column inner Y faces
   - `XY-001` / `XY-002` motor mount walls shifted from `±24.0` to **`±26.0 mm`** so outer flange face sits strictly flush on `X = 20.00` / `W - 20.00 mm`.
2. **Z-rod vs. leadscrew bed-rail setback (`35.75` vs `38.50 mm`):**
   - `Z_Shaft_Clamp_v1.2`: rear 2020 inner face `-22.50`, rod bore `+1.25` → **`23.75 mm`**
   - `Z_Carriage_v1.1` (& `Z-003`): rod center to bed-rail rear flange face → **`12.00 mm`**
     → **Bed side-rail rear cut ends = `23.75 + 12.00 = 35.75 mm`** from rear inner frame face
   - `Z_Motor_v1.1`: rear 2020 inner face `-22.50`, leadscrew bore `0.00` → **`22.50 mm`**
   - `Z_nut_mount_v1.1`: bed cross-rail rear face `-9.00`, leadscrew bore `+7.00` → **`16.00 mm`**
     → **Bed cross-rail rear face = `22.50 + 16.00 = 38.50 mm`** from rear inner frame face
   - **Resolution:** Bed cross-rail slides **`2.75 mm` forward** in the side-rail T-slots so both the `12 mm` rods and `T8×8` brass nut stay strictly concentric (`0.00 mm` error).

### `Z-001` (Original) vs. `Z-003` (Printed Compliant Bushing Redesign)
- **`Z-001` (`Original/Z_Carriage_v1.1.stl`):** `42.00 × 63.00 × 12.00 mm`, `12,660.7 mm³`, watertight. Cradle Ø`21.30 mm` × `57.40 mm` span (`LM12LUU` 12×21×57 mm). M5 holes Ø`5.30 mm` at `32.00 mm` pitch, `5.00 mm` flange, `rod_offset = 12.00 mm`. Clamp M3 holes Ø`3.30 mm` at `26.00 × 29.25 mm` pitch (slight `0.25 mm` Y asymmetry: `-72.75` vs `-43.50` around `-58.00`).
- **`Z-002` (`Original/Z_Carriage_clamp_v1.1.stl`):** `32.00 × 13.50 × 12.00 mm`, `1,770.0 mm³`, watertight. Cradle Ø`21.00 mm`, M3 holes at `±13.00 mm` (`26.00 mm` pitch).
- **`Z-003` (`HyperCube_Z_Carriage_Printed_Bushing.sc`/`.step`, original snapshot = `stl/L45/bore_12.45mm`):** `CAD` params: `rod_d=12`, `radial_clr=0.225` (`bore_d=12.45 mm`), `n_teeth=12`, `tooth_w=1.80`, `tooth_depth=1.60`, `chamfer_bore=0.80`, `carriage_L=45.00`, `rod_offset=12.00`, `barrel_wall=2.8`, `mount_pitch=32.00`, `mount_hole_d=5.40` (teardrop), `flange_t=5.00`, `ear_end_margin=5.5` (`W=43.00 mm`).
  - **Drop-in delta vs `Z-001`:** `rod_offset Δ = 0.00 mm`, `mount_pitch Δ = 0.00 mm`, `flange_t Δ = 0.00 mm`, `axial L Δ = -18.00 mm` (`45` vs `63 mm`).
  - *Later root/stl revisions observed on 12/30:* `bore_12.48mm` and `bore_12.50mm` exist in `stl/` and `3mf/`. (Original `HyperCube_Z_Carriage_Printed_Bushing.stl` = `L45 / 12.45 mm`, 18,122 tris, 906,184 B, `17,738.5 mm³`.)
- **Fit test guidance for `8 mm/s` Z:** At `12.48 mm` CAD printing around **`12.06 mm` actual** (`0.42 mm` shrinkage), aim for a **slightly loose zero-drag sliding fit (`~12.10–12.14 mm` actual → CAD `12.52–12.55 mm`)**, NOT snug. Cantilevered bed gravity preloads the bushing against opposite rod sides (kills wobble); stick-slip on a tight PLA/PETG bore causes stalls/skipped steps on `T8×8`. Align seam on flat back, check rod bow/ovality, lube lightly with PTFE/silicone, and note `L63` resists tipping 40% better than `L45`.

### All 27 `Original/` STLs Summary (bbox mm, vol mm³, wt)
| ID | File | BBox (X×Y×Z mm) | Vol (mm³) | WT | Key Measured Features |
| --- | --- | --- | ---: | --- | --- |
| `XY-001` | `XY_Motor_left.stl` | `70.00×54.00×31.00` | 20,881.8 | T | NEMA17 `31×31`, pilot `22.20`, 2× M5 `5.30` (distinct non-mirror!) |
| `XY-002` | `XY_Motor_right.stl` | `70.00×54.00×31.00` | 21,765.7 | T | NEMA17 `31×31`, pilot `22.20`, 2× M5 `5.30` (offset Y `-6.0` vs `+6.0`) |
| `XY-003` | `XY_Idler.stl` (×2) | `15.75×28.00×34.00` | 4,089.2 | T | Belt slots `Z=[5,14]` & `[19,28]` (**`14.00 mm` gap**), M3 axle `3.30`, bosses `4.80`, 2× M5 `5.30` |
| `XY-004` | `XY_Joiner_v1.1.stl` (×2) | `40.00×68.00×39.00` | 22,775.0 | T | X-rod pitch **`51.50`** (`±25.75`), X-rod bore **`10.30`**, Y cradle **`15.45`**, idler Z gap **`13.00`** (`1.00 mm` Δ vs `XY-003`) |
| `XY-005` | `XY_Clamp_v1.1.stl` (×2) | `40.00×29.00×10.00` | 6,703.4 | T | Y cradle `15.45`, 4× M3 `3.30` |
| `XY-006` | `Y_Shaft_Clamp.stl` (×3) | `34.00×17.10×8.00` | 1,604.8 | T | Rod bore **`8.20`**, 2× M5 `5.20` (`22.50` pitch), M3 pinch `3.30` |
| `XY-007` | `Y_Shaft_Clamp_Left_Motor.stl` | `40.25×17.10×8.00` | 1,501.5 | T | Rod bore `8.20`, asymmetric M5 pitch `29.75` (`-11.25..+18.50`) |
| `XY-008` | `Y_EndStop.stl` | `24.00×11.45×5.00` | 387.2 | T | 2× M3 `3.00` (`19.00` pitch) |
| `XY-009` | `X_Carriage_v1.2.stl` | `63.50×80.00×16.75` | 32,387.6 | T | X-bearing seats `15.50` at `±25.75`, E3D pattern `17.0×19.0`, belt clamp 3× M3 `3.00` |
| `XY-010` | `X_Carriage_beltclamp.stl` | `6.00×32.00×2.50` | 413.7 | T | 3× M3 `3.00` (`13.25` pitch) |
| `XY-011` | `Dual_bushing_holder.stl` (×2) | `29.00×15.00×40.00` | 2,766.2 | T | OD **`15.00`**, ID **`12.30`** (for `10×12` bushings) |
| `Z-001` | `Z_Carriage_v1.1.stl` (×2) | `42.00×63.00×12.00` | 12,660.7 | T | Cradle `21.30×57.40`, M5 `5.30` (`32.00` pitch), rod offset `12.00` |
| `Z-002` | `Z_Carriage_clamp_v1.1.stl` (×4) | `32.00×13.50×12.00` | 1,770.0 | T | Cradle `21.00`, 2× M3 `3.30` (`26.00` pitch) |
| `Z-004` | `Z_Motor_v1.1.stl` | `79.00×64.00×25.00` | 19,256.1 | T | NEMA17 `31×31`, pilot `22.20`, 2× M5 `5.30` (`65.00` pitch), LS offset `22.50` |
| `Z-005` | `Z_nut_mount_v1.1.stl` | `42.00×47.00×25.00` | 8,170.1 | T | Bore `10.30`, flange recess `22.00`, 4× M3 on `16.00` BCD, 2× M5 (`27.00` pitch), offset `16.00` |
| `Z-006` | `Z_Shaft_Clamp_v1.2.stl` (×4) | `18.50×53.00×25.00` | 5,812.0 | T | Bore **`12.30`**, M5 `5.30`, rod offset `23.75` |
| `Z-007` | `Z_EndStop_v1.2.stl` | `40.00×16.00×21.90` | 4,549.2 | T | Bore `12.00`, 2× M3 `3.00` |
| `Z-008` | `Z_EndStop_Adjust_v1.1.stl` | `20.00×23.00×20.00` | 3,642.0 | T | M5 `5.30`, M3 `3.00` |
| `BED-001` | `Bed_Support_v1.1.stl` (×4) | `40.00×25.00×10.00` | 2,513.9 | T | M5 `5.30`, M3 `3.30` |
| `HE-001` | `E3D_mount_v1.1.stl` | `45.00×84.50×32.50` | 22,731.8 | T | E3D groove `16.20 / 12.20`, clamp `26.00` pitch, M4 `4.50` (5015 fan) |
| `HE-002` | `E3D_clamp.stl` | `38.00×12.00×11.75` | 3,934.4 | T | E3D groove `16.20 / 12.20`, 2× M3 `3.00` + `6.50` hex pockets |
| `HE-003` | `E3D_sensor_mount_v1.2.stl` | `16.16×31.15×13.00` | 2,402.6 | T | Bore `12.30` (LJ12A3 probe; NOT installed) |
| `HE-004` | `Fan_Duct_v1.2.stl` | `34.00×58.01×14.80` | 2,943.7 | T | 2× M3 `3.00` (NOT installed) |
| `HE-005` | `Bowden_Motor_v1.1.stl` | `62.00×47.00×16.00` | 15,220.6 | **F** | **Non-watertight!** Replaced on printer by `2020_Extruder_Motor_Mount.stl` |
| `HE-006` | `Bowden_Idler.stl` | `12.60×39.25×14.99` | 2,291.4 | T | Reference only |
| `HE-007` | `Bowden_Knob.stl` | `14.97×14.97×9.00` | 979.5 | T | `6.50` nut trap (reference only) |
| `HE-008` | `Spool_Axle_Clamp.stl` | `20.00×40.00×17.94` | 6,078.5 | T | Bore `8.20` (M8 threaded rod), 2× M5 `5.30` |

### `CAD/` Hardware Models Summary (Units & Traps!)
| File | Unit | Key Specs / Caveats |
| --- | --- | --- |
| `nema17_motor_40mm.step` | `mm` | `42×42×40 mm` body, pilot `22 mm`, shaft `5 mm`, total `61 mm` |
| `6627T67_Stepper Motor.STEP` | **`inch`** | **Trap!** McMaster `1.679 in = 42.65 mm` face, includes cable (`12.86 in`) |
| `GT2.sc` | `mm` | 20T, `2 mm` pitch, `6 mm` belt, `PD 12.732`, `OD 12.224`, `shaft_d=5`, **`grub_d=4`** (check M3 vs M4) |
| `3693N11_...Idler Pulley.STEP` | `mm` | McMaster GT2 idler, flange `15.0`, OD `12.22`, width `11.4`, bore `5.0` |
| `4481N77_Steel Ball Bearing.STEP` | `mm` | **Unflanged `623ZZ`** (`3×10×4 mm`) — photos/BOM use **flanged `F623ZZ`** |
| `625ZZ Bearing v10.sc` | `mm` | `5×16×5 mm` (not used in STLs) |
| `LM8UU.STEP` / `lm8uu.sc` | `mm` | `8×15×24 mm` — **user's Y axis uses `LM8LUU` (45 mm)!** |
| `LeadScrew 8mm x 2mmPitch.STEP` | `mm` | `8 mm` OD, `200 mm` L (filename refers to `2 mm` pitch; user confirmed **4-start = `8 mm/rev` lead**) |
| `LeadScrew Nut 8mm x 2mmPitch.STEP` | `mm` | Flange `22.0`, barrel `10.2`, 4× `3.5` holes (`16.0` BCD) |
| `Acople Flexible.sc` | `mm` | `5×8 mm` flexible coupler, OD `18–20`, L `25 mm` |
| `4020fan.STEP` | `mm` | `40×40×20 mm` fan |
| `RAMPs14.sc` | `mm` | RAMPS 1.4 board (70 features) |
| `RAMPs14.stp` | **`m`** | **Trap!** Units in meters (`0.244 × 0.066 × 0.335 m`) |

---

## 6. Reference Analysis: Printrbot Play (`Reference/play-complete.sc`)

`16.1 MB`, `solidcraft/102`, `solidcraft-container/1`, `1,298` cached bodies, `385` features, `128` components, `326` occurrences, `308` joints (`293 rigid`, `10 revolute`, `5 slider`, all hidden), `9` assembly couplings (`screw` pitch `1.5875 mm` + `rack_pinion` radius `6.3662 mm` = 20T GT2!), `70` `cable_routes` → `cable_body` solids (routes hidden), `33` external `links` (`vitamins/*.sc` + `new-parts/*.sc` with `configuration` rows), `26` native SolidCraft fasteners named by function (`Z motor screw M3 x 6`, etc.) + `54` `thread` features, `0` global `params`, `configs` table for colors & suppressing alternate parts, per-face PBR overrides (e.g. nozzle tip), selective STEP import (`skip: 251` of 292 bodies) + `remove` + `body_transfer` + honest `"assumed"` feature names. Full report: `Documentation/PlayReferenceAnalysis.md`.

**Patterns to adopt for HyperCube SolidCraft:**
- Subassembly tree matching build order (`Frame_2020`, `Z_Axis_Bed`, `XY_Gantry`, `X_Carriage_Hotend`, `Electronics_PSU_LCD`, `Extruder_Bowden`).
- One assembly, two `configs`: `As_Built` (`Z_Carriage_v1.1` + clamps + `LM12LUU`) vs. `Redesigned_Z_Bushing` (`Z-003`).
- `screw` coupling (`lead = 8.0 mm/rev`) + CoreXY `rack_pinion` couplings (`radius = 6.3662 mm`).
- Hidden `cable_routes` for PTFE, hotend harness, motor leads, LCD ribbons, PSU DC lines.

---

## 7. Complete Inventory of Files Created by Datum (`Documentation/`)

- **Docs:** `README.md`, `Assembly.md`, `assembly.yaml` (105 KB), `BOM.csv` (15 KB, 85+ rows; note active STL screw tally: `M5×10`: 37, `M3×10`: 22, `M3×12`: 12, `M3×16`: 25, `M3×20`: 4, `M3×25`: 4, `M3×30`: 5, `M3×40`: 2, `M4×20`: 1; nuts: `M5 T-nut`: 37, `M3 hex`: 48, `M3 Nyloc`: 6, `M3 wing`: 4, `M4 hex`: 1 — Tech2C BOM pack only had `35× M3 hex` + `35× M3 Nyloc`), `OpenQuestions.md`, `Verification.md`, `PlayReferenceAnalysis.md`.
- **28 Part datasheets:** `Documentation/Parts/{BED-001, HE-001..008, XY-001..011, Z-001..008}.md`.
- **As-built CAD:** `Documentation/cad/hypercube_as_built.step` (**97 named B-Rep parts, 3,199,427 B**), `Documentation/cad/hypercube_as_built.glb` (576,980 B), plus archived uploaded STLs in `Documentation/cad/sources/`.
- **Renders:** `Documentation/renders/{assembly_views, cad_overview_as_built, compare_sheet_1, compare_sheet_2, z_carriage_comparison}.png` + 28 renders in `Documentation/renders/parts/`.
- **Data JSONs:** `Documentation/data/{cad_measurements, exact_features, play_reference_analysis, stl_measurements, targeted_bores, uploaded_stls, verification}.json`.
- **Scripts (9):** `measure_stls.py`, `inspect_cad_sources.py`, `measure_bores_and_traps.py`, `measure_slices_exact.py`, `compute_kinematics.py`, `build_assembly_and_verify.py`, `generate_docs.py`, `build_as_built_cad.py`, `render_photo_matched.py`.

---

## 8. Key Tech2C Reference BOM Notes (Treat as `EST`, NOT Fact)

Print settings from BOM: `3` perimeters, `3` top/bottom layers, `0.2 mm` layer height (or better), `50%` infill, no support required. Print 1 of everything except: `2× Z_Carriage_v1.1`, `4× Z_Carriage_Clamp_v1.1`, `4× Z_Shaft_Clamp_v1.2`, `2× XY_Clamp_v1.1`, `2× XY_Joiner_v1.1`, `2× XY_Idler`, `3× Y_Shaft_Clamp`, `4× Bed_Support_v1.1`, `2× Dual_Bushing_Holder`.

## 9. Recommended Next Steps After Restructuring

1. Update `assembly.yaml` & `build_as_built_cad.py` with the newly spotted **`XY_Joiner_8mm_v1.1.stl`**, **`enstopmicroswitch12mm.scad`**, and **`CAD/6485K23_Ball Rotary and Linear Bearing.STEP`** (and reconcile paths if folders move!).
2. Plug in the user's 6 remaining physical measurements (frame W×D×H, Z rod L, bed rails + plate, X/Y rod Ls, leadscrew L, setback/belt-gap/XY-L cap) into `PARAMS` and re-run `py -3.13 Documentation/scripts/build_as_built_cad.py` + `render_photo_matched.py`.
3. Note existing `CAD_Assembly/` directory (`HyperCube_AsBuilt.sc` / `.step` / `HyperCube_Redesigned_Z_Bushing.step`) if merging or archiving alongside `Documentation/cad/`.
4. Keep `Z-003` bore test iterating toward `12.52–12.55 mm` CAD (`~12.10–12.14 mm` actual) for smooth `8 mm/s` Z travel.
