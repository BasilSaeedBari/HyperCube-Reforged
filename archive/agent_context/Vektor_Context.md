# Vektor_Context.md — Complete Engineering Memory & State Dump

- **Agent Name:** **Vektor**
- **Role:** CAD Modeling & Verification Agent (SolidCraft 0.76.0)
- **Dump Timestamp:** 2026-12-30 23:05 (UTC+05:00)
- **Conversation ID:** `a71d1bff-8155-47a8-9afb-0359696cac44`
- **Project Root (Pre-Restructure):** `D:\NextCloud\Documents\Jiddat3D\3DPrinting\HyperCubePartsRedesign`
- **Scratch Scripts & Logs (Outside Repo, Persisted):** `C:\Users\Basil Saeed Bari\.gemini\antigravity\brain\a71d1bff-8155-47a8-9afb-0359696cac44\scratch\`

---

## 1. Mission, Constraints & Source Hierarchy

### Core Goal
Build an editable, fully parametric SolidCraft (`.sc`) assembly of the user's **as-built HyperCube CoreXY 3D printer**, so the user can compare it 1:1 against their physical machine and redesign parts (starting with the printed Z-axis bushing carriage). Free build: no 200×200×200 mm print volume requirement.

### Non-Negotiable Rules
1. **Source Truth Priority:** User physical measurements → CAD/STEP/STL geometry → latest `Documentation/OpenQuestions.md` → other docs → photos (`Images/MyOwn/`).
2. **Never Overwrite Source Files:** `Original/`, `Printed/`, `CAD/`, `Images/`, `Reference/` (strictly read-only), `Documentation/*.md`, and root `.sc`/`.step` files must NEVER be overwritten or edited. All generated work lives inside `CAD_Assembly/` (plus user-uploaded files archived in `Documentation/cad/sources/`).
3. **Never Hide Collisions:** Never move a part away from its mounting holes just to clear an interference. Report real overlaps honestly.
4. **Update Stale Docs in New README Only:** Do not edit `Documentation/Assembly.md`, `Documentation/Verification.md`, or `Documentation/scripts/build_as_built_cad.py`; document corrections exclusively in `CAD_Assembly/README_APPROX_AND_OPEN.md`.
5. **Reopen & Verify STEP Exports:** Always reopen exported STEP files in SolidCraft (`eval` + `snapshot`) and visually inspect renders before claiming completion.

---

## 2. Chronological Record of Approved User Decisions

1. **Extrusions:** Use the `techsquid-extrusions` SolidCraft plugin for all 15 extrusions (12 frame + 3 bed), `slot: "T-slot", size: "2020"` (MISUMI 5-series 6 mm slot), with lengths bound to master parameters.
   - Plugin path: `C:\Users\Basil Saeed Bari\AppData\Local\SolidCraft\plugins\techsquid-extrusions`
   - Recorded approval hash: `5a3d45b0705f22572101e8f77ca73741ddc99ed2a61240756e16b49fed9bfc63` (always pass `--keep-plugin-approvals` to `solidcraft-cli`).
2. **Frame Envelope (Option A):** Bare 2020 outer envelope **`380 × 343 × 350 mm`** (`350 mm` full-height vertical Z columns; `340 mm` X rails and `303 mm` Y rails butt between columns). Must remain fully parametric.
3. **Printed STLs (Option 1):** Keep original STLs untouched; convert copies with `mesh.convert` (`method: "standard"`) into `CAD_Assembly/printed_parts/*.sc`.
4. **X Smooth Rods & Joiner:** **8 mm X rods** (not 10 mm). User supplied `XY_Joiner_8mm_v1.1.stl` (archived at `Documentation/cad/sources/XY_Joiner_8mm_v1.1.stl`, converted to `CAD_Assembly/printed_parts/XY_Joiner_8mm_v1.1.sc`).
5. **Bed Side Rails:** **285 mm** (`bed_side_l = 285 mm`, `bed_cross_l = 135 mm`).
6. **Side-Mounted Z Carriage Layout:** Approved after photo comparison (`02_z_carriage_*_closeup.png`).
7. **Kinematics:** True CoreXY motion coupling is NOT required; independent X and Y sliders + screw-coupled Z leadscrew/bed are approved.
8. **XY Gantry Fixes (Approved):**
   - `XY_Motor_left.sc` on LEFT (`Z_top = y_rod_z - 7.5 = 274.50 mm`), `XY_Motor_right.sc` on RIGHT (`Z_top = y_rod_z - 19.5 = 262.50 mm`), both using rotation `R2 = [[0,1,0],[1,0,0],[0,0,-1]]`, concentric M5 with `Y_Shaft_Clamp_Left_Motor`, `0.000 mm³` mount-to-clamp overlap.
   - Right `XY_Joiner_8mm_v1.1` flipped 180° around Y (matching `Images/MyOwn/WhatsApp Image 2026-12-29 at 9.29.15 PM.jpeg`).
   - All CoreXY belt legs strictly parallel to X or Y at `Z = 289.0 mm` (upper green) and `Z = 275.0 mm` (lower black), attached to X carriage clamps and bound to owning occurrences so belts follow `frame_w` automatically (`340 / 380 / 420 mm` tested).
9. **X Carriage / Hotend / Nozzle Reach (Approved):**
   - E3D V6 (`e3d_v6_hotend_APPROX.sc`), 3010 heatsink fan, 5015 blower, 1.00 mm real clamp gap at `Y = 124.75 mm`, nozzle tip at `Z = 228.10 mm`.
   - Nozzle reach vs. bed diagnosed (`04_nozzle_reach_vs_bed_top.png`): rear 16 mm unreachability caused mainly by `Bed_Plate_MK3_EST` sitting ~12–13 mm too far back (`Y = 55.75..255.75`) plus 199 mm physical Y hard-stop stroke on 343 mm depth.
10. **Extruder & Electronics (Approved):**
    - Rear-right column `+X` face: `2020_Extruder_Motor_Mount` (pink) + `nema17_40mm` + `motor_rear_cap_APPROX` + `mk8_extruder_APPROX` (Ø5.5 mm shaft bore, outward lever `+X`).
    - Rear-right column `+Y` face: `RAMPS_mount` (pink) + `ramps14.sc` (`CAD/RAMPs14.sc` copy, 438 bodies / 166 open).
    - Bottom-left Y rail `+X` inner face: `meanwell_se450_12.sc` centered at `Y = frame_d / 2 = 171.5 mm` (`+9.0 mm` clear of FL and RL 3-way corner brackets).
    - Front bottom X rail: `2× RepRapDiscount_LCD_mount` (pink, `32.7°` / `1.0 rad` tilt) + `lcd2004_pcb_APPROX.sc`.
11. **Z Endstop, Bed EST & X Endstop Final Adjustments:**
    - White Z-endstop holder (`enstopmicroswitch12mm.scad`, archived at `Documentation/cad/sources/enstopmicroswitch12mm.scad`) **remodeled 100% parametrically in SolidCraft** as `CAD_Assembly/printed_parts/Z_Endstop_Holder_APPROX.sc` + `CAD_Assembly/vitamins/microswitch_submini_APPROX.sc`, mounted on the **right 12 mm Z rod** near RAMPS, height calibrated so microswitch clicks right as nozzle meets bed (`Z = 228.10 mm`), wire routed to RAMPS Z-min.
    - Front-rail-to-bed distance left blank (`[__ mm]`) by user → kept `Bed_Plate_MK3_EST` at `Y = 55.75..255.75 mm` (`35.75 mm` from front rail inner face) and documented as `EST`.
    - `X_EndStop_Nano` shifted `3 mm` left (`y_rod_x_l + 47 mm`, `X = 50.0..64.0 mm`, `+1.0 mm` clear of `XY_Joiner_8mm_L`), expanding collision-free `X_Carriage_Slide` to `[-98, +100] mm` (nozzle `X = 92.00..290.00 mm`).
12. **Post-Build Recheck Sync (10:54 PM):**
    - User modified root `HyperCube_Z_Carriage_Printed_Bushing.sc` at `2026-12-30 22:54:37` (`radial_clr = 0.250 mm`, `bore_d = 12.50 mm`, `vol = 17,718.15 mm³`).
    - Rebuilt `HyperCube_AsBuilt.sc` (v9) pulling in the updated bushing, bound `y_rod_l = frame_d - 2 * ext_size`, re-exported and reopened both STEP files (`614/614` and `608/608`), and refreshed all `06_*` and `07_*` screenshots.

---

## 3. Complete File Inventory (Pre-Restructure)

### Master Deliverables in `CAD_Assembly/`
- `CAD_Assembly/HyperCube_AsBuilt.sc` — `38.31 MB` (ZIP-compressed via `file.save`), `614` bodies (`As_Built`) / `608` bodies (`Redesigned_Z_Bushing`)
- `CAD_Assembly/HyperCube_AsBuilt.step` — `136.29 MB` (`614 / 614` bodies verified on reopen, `vol = 3,804,673.5 mm³`, `mass = 6691.3 g`, `166` open bodies inside `RAMPS_14_Mega`)
- `CAD_Assembly/HyperCube_Redesigned_Z_Bushing.step` — `131.19 MB` (`608 / 608` bodies verified on reopen, `vol = 3,781,224.3 mm³`, `mass = 6661.1 g`, `166` open bodies inside `RAMPS_14_Mega`, both bushings `17,718.15 mm³`)
- `CAD_Assembly/README_APPROX_AND_OPEN.md` — full user-facing summary of `APPROX`, `EST`, overlaps, exclusions, `ramps14.sc`, nozzle reach, and stale-doc corrections

### Linked External Root Part
- `HyperCube_Z_Carriage_Printed_Bushing.sc` (workspace root, linked into `Z_Carriage_Redesign_Group` inside `HyperCube_AsBuilt.sc` — **NOTE: if moved during restructuring, update link paths!**)

### `CAD_Assembly/printed_parts/` (26 files)
- Converted from `Original/` & `CAD/` STLs (`mesh.convert standard`):
  `2020_Extruder_Motor_Mount.sc`, `3-way-2020.sc`, `Bed_Corner_Bracket_M4.sc` (normalized to origin), `Bed_Support_v1.1.sc`, `Dual_bushing_holder.sc` *(unused in assembly)*, `E3D_clamp.sc`, `E3D_mount_v1.1.sc`, `EndStopNano_8mm.sc`, `RAMPS_mount.sc`, `RepRapDiscount_LCD_mount.sc`, `X_Carriage_beltclamp.sc`, `X_Carriage_v1.2.sc`, `XY_Clamp_v1.1.sc`, `XY_Idler.sc`, `XY_Joiner_8mm_v1.1.sc`, `XY_Motor_left.sc`, `XY_Motor_right.sc`, `Y_Shaft_Clamp.sc`, `Y_Shaft_Clamp_Left_Motor.sc`, `Z_Carriage_clamp_v1.1.sc`, `Z_Carriage_v1.1.sc`, `Z_Motor_v1.1.sc`, `Z_nut_mount_v1.1.sc`, `Z_Shaft_Clamp_v1.2.sc`.
- Native Parametric SolidCraft Part:
  `Z_Endstop_Holder_APPROX.sc` (`100 KB`, 1 closed body, `2684.0 mm³`, bbox `[-10..10, -3.93..15.0, 0..14.0]`, parameters: `rod_d=12`, `rod_clearance=0.10`, `switch_w=13.20`, `switch_d=5.80`, `part_height=14.0`, `clip_wall=3.0`, `back_wall=3.5`).

### `CAD_Assembly/vitamins/` (21 files)
- Real/Converted STEP hardware:
  `coupler_5x8.sc`, `f623zz.sc`, `gt2_20t_pulley.sc`, `lm12luu.sc`, `lm8luu.sc`, `lm8uu.sc`, `nema17_40mm.sc`, `ramps14.sc` (`3.15 MB`, `438` bodies / `166` open from `CAD/RAMPs14.sc`), `t8_brass_nut.sc`.
- Parametric/APPROX vitamins:
  `e3d_v6_hotend_APPROX.sc`, `fan_3010_APPROX.sc`, `fan_5015_APPROX.sc`, `lcd2004_pcb_APPROX.sc`, `meanwell_se450_12.sc`, `microswitch_submini_APPROX.sc` (6 closed bodies), `mk8_extruder_APPROX.sc`, `motor_rear_cap_APPROX.sc`, `z_rod_block_APPROX.sc` *(early placeholder, superseded and NOT used in assembly)*.
- Fasteners (minor/clearance shank diameters — `Ø4.8 mm` for M5, `Ø2.45 mm` ISO minor dia for M3):
  `m5x10_shcs.sc`, `m5x8_shcs.sc`, `m3x10_shcs.sc`, `m3x16_shcs.sc`, `m3x30_shcs.sc`.

### `CAD_Assembly/screenshots/` (37 PNGs)
- `01_frame_iso.png`
- `02_z_bed_rear_iso.png`, `02_z_carriage_left_closeup.png`, `02_z_carriage_right_closeup.png`, `02_z_carriage_redesign_closeup.png`
- `03_xy_gantry_front.png`, `03_xy_gantry_iso.png`, `03_xy_gantry_top.png`, `03_xy_gantry_top_front_end.png`, `03_xy_gantry_top_rear_end.png`, `03_xy_joiner_left_closeup.png`, `03_xy_motor_left_closeup.png`, `03_xy_motor_right_closeup.png`
- `04_nozzle_reach_vs_bed_top.png`, `04_param_340_top.png`, `04_param_420_top.png`, `04_travel_x_left.png`, `04_travel_x_right.png`, `04_travel_y_front.png`, `04_travel_y_rear.png`, `04_x_carriage_front.png`, `04_x_carriage_hotend_closeup.png`, `04_x_carriage_rear_beltclamps.png`, `04_x_carriage_side.png`, `04_x_carriage_top.png`
- `05_extruder_ramps_rear_closeup.png`, `05_extruder_ramps_side_closeup.png`, `05_full_iso_front_right.png`, `05_full_iso_rear_right.png`, `05_lcd_front_closeup.png`, `05_psu_left_closeup.png`
- `06_final_iso_front_right.png`, `06_final_iso_rear_right.png`, `06_final_redesigned_z_iso.png`, `06_z_endstop_ramps_closeup.png` *(all 4 refreshed from v9!)*
- `07_step_asbuilt_verify.png`, `07_step_redesign_verify.png` *(both rendered directly from reopened v9 `.step` files!)*

### Archived User Uploads
- `Documentation/cad/sources/XY_Joiner_8mm_v1.1.stl`
- `Documentation/cad/sources/enstopmicroswitch12mm.scad`

### Master Build Script (in Scratch, Reproducible From Scratch!)
- `C:\Users\Basil Saeed Bari\.gemini\antigravity\brain\a71d1bff-8155-47a8-9afb-0359696cac44\scratch\stage6_final_v9.json` (296 SolidCraft JSON commands that build `HyperCube_AsBuilt.sc` end-to-end from the `printed_parts/`, `vitamins/`, `HyperCube_Z_Carriage_Printed_Bushing.sc`, and `techsquid-extrusions` plugin!).
- Vitamin/part builder scripts also in scratch: `build_z_endstop_holder.json`, `build_microswitch.json`, `vit_m3x10_shcs.json`, `vit_m3x16_shcs.json`, `vit_m3x30_shcs.json`, `vit_m5x8_shcs.json`, `vit_m5x10_shcs.json`, `vit_meanwell_se450_12.json`, `vit_mk8_extruder_APPROX.json`, `vit_motor_rear_cap_APPROX.json`, `export_both_steps.json`, `verify_v6_fast.json`, `final_audit.json`.

---

## 4. Coordinate System, Master Parameters & Subassembly Architecture

### World Coordinate Convention
- **Origin `(0, 0, 0)`:** Bottom-front-left outer corner of the bare 2020 aluminum frame.
- **`+X`:** Left → Right (`0..frame_w`, nominal `0..380 mm`; center `X = 190 mm`).
- **`+Y`:** Front → Rear (`0..frame_d`, nominal `0..343 mm`; center `Y = 171.5 mm`).
- **`+Z`:** Bottom → Top (`0..frame_h`, nominal `0..350 mm`).

### Master & Derived Parameters (`HyperCube_AsBuilt.sc`)
```text
frame_w          = 380 mm
frame_d          = 343 mm
frame_h          = 350 mm
ext_size         = 20 mm
bed_side_l       = 285 mm
bed_cross_l      = 135 mm
bed_w            = 200 mm
bed_d            = 200 mm
bed_t            = 3 mm
x_rod_d          = 8 mm
y_rod_d          = 8 mm
z_rod_d          = 12 mm
x_rod_l          = frame_w - 22 mm              (= 358.00 mm)
y_rod_l          = frame_d - 2 * ext_size       (= 303.00 mm)
z_rod_l          = 400 mm
leadscrew_d      = 8 mm
leadscrew_l      = 300 mm                       (EST)
bed_z            = 185 mm                       (nominal Z center of bed 2020 rails)
z_ls_x           = frame_w / 2                  (= 190.00 mm)
z_ls_y           = frame_d - ext_size - 22.5 mm (= 300.50 mm)
z_rod_y          = frame_d - ext_size - 23.75 mm(= 299.25 mm)
bed_side_x_off   = bed_cross_l / 2 + ext_size / 2 (= 77.50 mm)
z_rod_x_off      = bed_cross_l / 2 + ext_size + 12 mm (= 99.50 mm)
bed_side_rear_y  = z_rod_y + 21 mm              (= 320.25 mm; 2.75 mm clear of rear rail)
bed_cross_rear_y = z_ls_y - 16 mm               (= 284.50 mm)
y_rod_x_l        = ext_size / 2                 (= 10.00 mm)
y_rod_x_r        = frame_w - ext_size / 2       (= 370.00 mm)
y_rod_z          = frame_h - 68 mm              (= 282.00 mm)
x_rod_pitch      = 51.5 mm                      (X_Rod_Hi Z=307.75, X_Rod_Lo Z=256.25; Wait: 282 +- 25.75 = 307.75 & 256.25!)
gantry_y         = frame_d / 2                  (= 171.50 mm)
belt_hi_z        = y_rod_z + 7 mm               (= 289.00 mm)
belt_lo_z        = y_rod_z - 7 mm               (= 275.00 mm)
```
*(Model dimension bindings `d1..d22` bind all 15 extrusions, 6 smooth rods, leadscrew, and bed plate directly to these master parameters.)*

### Component Tree & Configuration Suppression IDs
```text
root
├── Frame_2020:1 (GROUNDED)
│   ├── Rail_2020_Z:1..4 (350 mm), Rail_2020_X:1..4 (340 mm), Rail_2020_Y:1..4 (303 mm)
│   ├── Corner_3Way_2020:1..8
│   ├── Z_Fixed_Hardware:1 (Z_Motor_Mount, Z_NEMA17, 4× Z_Shaft_Clamp, Z_Rod_L, Z_Rod_R, Z_Endstop_Holder_APPROX, Z_Endstop_Microswitch_APPROX)
│   ├── XY_Fixed_Hardware:1 (Y_Shaft_Clamp_FL, 3× Y_Shaft_Clamp, XY_Motor_Left_Mnt, XY_NEMA17_L, XY_L_RearCap_APPROX, XY_Motor_Right_Mnt, XY_NEMA17_R, 2× XY_Idler_Mnt, 8× F623ZZ, Y_Rod_L, Y_Rod_R, Y_EndStop_Nano)
│   ├── Extruder_Bowden:1 (Extruder_Mount, Extruder_NEMA17, Extruder_RearCap_APPROX, MK8_Extruder_APPROX)
│   ├── Electronics_PSU_LCD:1 (RAMPS_Mount, RAMPS_14_Mega, PSU_MeanWell_SE450, 2× LCD_Mount, LCD2004_PCB_APPROX)
│   └── Fasteners_Hardware:1 (32 frame/motor/idler/extruder/RAMPS SHCS bolts)
├── Z_Leadscrew_Asm:1 (Z_Coupler_5x8, Z_Leadscrew_T8) — Z_Leadscrew_Rev (revolute)
├── Z_Bed_Carriage:1 — Z_Bed_Slide (slider, screw-coupled to Z_Leadscrew_Rev at 8 mm/rev)
│   ├── 2× Bed_Rail_Side (285 mm), 1× Bed_Rail_Cross (135 mm), 4× Bed_Corner_Brk
│   ├── Z_Nut_Mount, Z_T8_Brass_Nut, 4× Bed_Support, Bed_Plate_MK3_EST
│   ├── Z_Carriage_AsBuilt_Group:1 (occ ID = 100) [2× Z_Carriage_v1.1, 4× Z_Carriage_clamp_v1.1, 2× LM12LUU]
│   └── Z_Carriage_Redesign_Group:1 (occ ID = 116) [2× linked HyperCube_Z_Carriage_Printed_Bushing.sc]
├── XY_Pulley_L:1 (GT2_Pulley_L) — XY_Pulley_L_Rev (revolute)
├── XY_Pulley_R:1 (GT2_Pulley_R) — XY_Pulley_R_Rev (revolute)
├── XY_Gantry_Moving:1 — Y_Gantry_Slide (slider, limits [-80, +115] mm)
│   ├── 2× XY_Joiner_8mm, 2× XY_Clamp, 2× Y_LM8LUU, 8× F623ZZ, X_Rod_Hi, X_Rod_Lo, X_EndStop_Nano (at y_rod_x_l + 47 mm)
├── X_Carriage_Hotend:1 — X_Carriage_Slide (slider, limits [-98, +100] mm)
│   ├── X_Carriage_Body, X_BeltClamp, 4× X_LM8UU, E3D_Mount, E3D_Clamp, E3D_V6_APPROX, Fan_3010_APPROX, Fan_5015_APPROX
│   └── 5× M3 SHCS bolts (2× M3x16 on E3D_Clamp at X=±13.0, 3× M3x10 on X_BeltClamp at X=25, Z=y_rod_z ± 13.25 / 0)
└── Root Route Bodies (routes & joints folders hidden):
    ├── Belt_Upper_GREEN_Body, Belt_Lower_BLACK_Body (6 × 1.38 mm GT2 ribbons)
    ├── Bowden_PTFE_Tube_Body (Ø4.0 mm)
    ├── Cable_Z_Endstop_Body (Ø2.2 mm yellow)
    ├── Cable_Hotend_Harness_Body (Ø6.0 mm black)
    ├── Cable_LCD_Ribbon_1_Body (12.7 × 1.2 mm gray ribbon)
    └── Cable_PSU_12V_Red_Body, Cable_PSU_12V_Black_Body (Ø3.4 mm red/black)
```

### Configurations Table
- `As_Built` (active): `suppress_occurrence:100 = false`, `suppress_occurrence:116 = true` (`614` bodies)
- `Redesigned_Z_Bushing`: `suppress_occurrence:100 = true`, `suppress_occurrence:116 = false` (`608` bodies)
- **CRITICAL WARNING:** SolidCraft `config.configure` binds to numeric **occurrence IDs** (`100` & `116`). If any component is inserted/removed BEFORE `Z_Carriage_AsBuilt_Group` in a rebuild script, those IDs shift — ALWAYS verify `config.rebuild_all` target labels (`Suppress Occurrence: Z_Carriage_AsBuilt_Group:1` / `Z_Carriage_Redesign_Group:1`)!

---

## 5. Exact Geometry, Kinematics, Fasteners & Routes Reference

### CoreXY Pulley/Idler Centers & Belt Paths
- **Pulley L:** `(32.5, 48.5)`, **Pulley R:** `(frame_w - 32.5, 48.5)` (`347.5, 48.5`), pitch `R ≈ 6.32 mm`.
- **Rear Idlers:** `(31.25, frame_d - 23.5)` & `(frame_w - 31.25, frame_d - 23.5)`, `F623ZZ` `R ≈ 5.72 mm`.
- **Upper Green Belt (`Z = 289.0 mm`, `6 × 1.38 mm`):**
  `(172.2, 171.22, 289)` [X_Carriage_Hotend] → `(38.28, 171.22, 289)` [XY_Joiner_8mm:1] → `(38.87, 42.13, 289)` [XY_Motor_Left_Mnt] → `(26.13, 42.13, 289)` [XY_Motor_Left_Mnt] → `(25.53, 325.22, 289)` [XY_Idler_Mnt:1] → `(354.47, 325.22, 289)` [XY_Idler_Mnt:2] → `(354.72, 171.78, 289)` [XY_Joiner_8mm:2] → `(215, 171.78, 289)` [X_Carriage_Hotend].
- **Lower Black Belt (`Z = 275.0 mm`, `6 × 1.38 mm`):**
  `(215, 171.22, 275)` [X_Carriage_Hotend] → `(341.72, 171.22, 275)` [XY_Joiner_8mm:2] → `(341.13, 42.13, 275)` [XY_Motor_Right_Mnt] → `(353.87, 42.13, 275)` [XY_Motor_Right_Mnt] → `(354.47, 325.22, 275)` [XY_Idler_Mnt:2] → `(25.53, 325.22, 275)` [XY_Idler_Mnt:1] → `(25.28, 171.78, 275)` [XY_Joiner_8mm:1] → `(172.2, 171.78, 275)` [X_Carriage_Hotend].

### Nozzle Reach, Travel Limits & Z-Home Calibration
- **Bed Plate (`Bed_Plate_MK3_EST`):** `X = 90.00..290.00 mm`, `Y = 55.75..255.75 mm`, nominal top `Z = 210.00 mm` (`bed_z + 25 mm`).
- **X Travel (`X_Carriage_Slide = [-98, +100] mm`):** Nozzle `X = 92.00..290.00 mm` (`198 mm` clean travel; `X_EndStop_Nano` spans `X = 50.0..64.0 mm`, `+1.0 mm` clear of `XY_Joiner_8mm_L` at `49.0 mm`, `0` collisions at `-98 mm`; `-100 mm` depresses endstop by `2 mm`).
- **Y Travel (`Y_Gantry_Slide = [-80, +115] mm`):** Nozzle `Y = 44.75..239.75 mm` (`195 mm`; hard stop `43.25..242.25 mm` = `199 mm`). Rear `16.0 mm` of `Bed_Plate_MK3_EST` is unreachable until physical front-rail-to-bed distance is measured (~12–13 mm forward shift expected).
- **Z Home (`Z_Leadscrew_Rev = +814.5°` → `Z_Bed_Slide = +18.10 mm`):**
  - `Bed_Plate_MK3_EST` top rises from `210.00 mm` → **`228.10 mm`** = exact `E3D_V6_APPROX` nozzle tip (`228.10 mm`).
  - `Z_Carriage_v1.1` top rises from `216.50 mm` → **`234.60 mm`** = exact `Microswitch_Lever_APPROX` bottom (`234.50..234.90 mm`).
  - `Z_Endstop_Holder_APPROX` sits on right 12 mm Z rod (`X = 289.5` center? Wait: `z_ls_x + z_rod_x_off = 190 + 99.5 = 289.50 mm`, `Y = 299.25 mm`, `Z = 236.80..250.80 mm`, `+1.45 mm` below `X_Rod_Lo` bottom `252.25 mm`).
  - **`Redesigned_Z_Bushing` Z-endstop shift:** `Z_Carriage_Printed_Bushing` spans `Z = 162.50..207.50 mm` at nominal (`9.00 mm` lower than `Z_Carriage_v1.1` top `216.50 mm`), so slide `Z_Endstop_Holder_APPROX` down `9.00 mm` physically when installing the redesigned bushings.

### Exact Fastener Hole Coordinates (All 37 Bolts Verified `0.000 mm³` Overlap)
- **`3-way-2020` (16× `M5x10_SHCS`):** Local holes `(15, 5, 38)` & `(43, 5, 10)` → world offsets **`10 mm` and `38 mm`** from each corner (NOT `35 mm`!).
- **`XY_Motor_L/R` (2× `M5x10_SHCS`):** `(25, 10, y_rod_z - 19)` & `(frame_w - 25, 10, y_rod_z - 31)`.
- **`Extruder_Mount` (2× `M5x8_SHCS`):** `(frame_w + 3, frame_d - 10, 238)` & `(frame_w + 3, frame_d - 10, 172)` (exact STL holes `205 ± 33.00`, `M5x8` clears T-slot floor).
- **`RAMPS_Mount` (2× `M3x10_SHCS`):** `(frame_w - 10, frame_d + 5, 235.0)` & `(frame_w - 10, frame_d + 5, 152.5)` (`RAMPS_mount.stl` has `Ø3.5 mm` M3 holes with `Ø10 mm` counterbore, NOT M5!).
- **`XY_NEMA17_L/R` (8× `M3x10_SHCS`):** `X = 17, 48` & `frame_w - 48, frame_w - 17`, `Y = 33, 64`, `Z = y_rod_z - 7.5` / `y_rod_z - 19.5` (`Ø2.45 mm` ISO minor dia clears `Ø2.5 mm` tapped holes in `nema17_40mm.sc`).
- **`XY_Idler_L/R` (2× `M3x30_SHCS`):** `(31.25, frame_d - 23.5, y_rod_z + 16.5)` & `(frame_w - 31.25, frame_d - 23.5, y_rod_z + 16.5)`.
- **`E3D_Clamp` (2× `M3x16_SHCS`):** `(±13.0, gantry_y - 59.0, y_rod_z)` in `X_Carriage_Hotend` (exact STL holes `±13.00 mm`).
- **`X_BeltClamp` (3× `M3x10_SHCS`):** `(25, gantry_y + 3.5, y_rod_z ± 13.25 / 0)` in `X_Carriage_Hotend` (exact STL pitch `13.25 mm`, `M3x10` stops cleanly inside boss).

### Exact Non-Colliding Cable & Bowden Routes (All 6 Verified `0.000 mm³` Overlap)
- `Bowden_PTFE_Tube` (`od=4, R=20`): `[404,350,239.2] → [398,338,372] → [300,240,398] → [190,124.75,358] → [190,124.75,300.2]` (straight vertical drop clears 5015 fan).
- `Cable_Z_Endstop` (`od=2.2, R=12`): `[274.5,299.25,249] → [268,330,249] → [292,362,230] → [322,372,192]`.
- `Cable_Hotend_Harness` (`od=6, R=16`): `[340,374,234] → [340,366,392] → [260,255,404] → [172,152,356] → [172,152,316]` (clears `Z_Rod_R`, `X_Rod_Hi`, `Fan_5015_APPROX`).
- `Cable_LCD_Ribbon_1` (`12.7×1.2 ribbon, R=6/8`): `[346,372,122] → [346,372,62] → [318,372,62] → [318,318,40] → [318,36,40] → [240,36,40] → [240,22,46]` (passes above `Corner_RR`, above bottom X rails, 14 mm above PSU cables).
- `Cable_PSU_12V_Red` (`od=3.4, R=8`): `[40,285,52] → [40,294,26] → [74,294,26] → [74,260,26] → [349,260,26] → [349,316,26] → [349,316,246] → [363,376,246] → [363,376,234]`.
- `Cable_PSU_12V_Black` (`od=3.4, R=8`): `[48,285,52] → [48,302,26] → [81,302,26] → [81,268,26] → [342,268,26] → [342,316,26] → [342,316,246] → [356,376,246] → [356,376,234]` (Red & Black never cross, clear PSU `X≤70`, `Z_Rod_L` `X≥84.5`, `Z_Coupler_5x8`, and RAMPS drivers).

---

## 6. Interference, Exclusions, `APPROX` & `EST` Summary

- **Unchecked Electronics Model:** `RAMPS_14_Mega` (`CAD_Assembly/vitamins/ramps14.sc`, copied from `CAD/RAMPs14.sc`) has `438` bodies / `166` open non-manifold shells (`Arduino-Mega`, `Solid1`, `Solid11` SMLib warnings) and internal SMD/header overlaps. Excluded from automated boolean checks (`timeline.suppress` during checks); visually & bbox-verified; exports and reopens cleanly in both STEP files.
- **Excluded Slow Pair:** `Z_Nut_Mount:1 ↔ Z_T8_Brass_Nut:1` (`Fillet2`) stalls SMLib boolean (>240 s) due to tangent mesh/solid contact; excluded via `exclude_pairs`.
- **Known Kept Overlaps (Intentional / STL Facet Artifacts):**
  - `Belt_Upper_GREEN ↔ GT2_Pulley_L` (`22.82 mm³`) & `Belt_Lower_BLACK ↔ GT2_Pulley_R` (`22.82 mm³`): intentional GT2 tooth mesh.
  - `Belt_Lower_BLACK ↔ X_Carriage_v1.2` (`4.34 mm³`): intentional belt-clamp slot grip.
  - `XY_Joiner_8mm_v1.1 (L & R) ↔ 4× F623ZZ` (`0.707 mm³` each): legacy STL pocket flange-lip graze.
  - `Bed_Rail_Side:1 ↔ Bed_Corner_Bracket_M4:3` (`0.055 mm³`): faceted-STL coplanar noise.
- **Kernel-Unchecked Tangent Pairs:** 3 `Bed_Rail ↔ Bed_Corner_Bracket_M4` coplanar pairs + (in `As_Built` only) 4 `LM12LUU ↔ Z_Carriage_clamp_v1.1` exact Ø21 mm cylinder-tangency pairs.
- **All 10 `APPROX` Parts:** `Z_Endstop_Holder_APPROX`, `Z_Endstop_Microswitch_APPROX`, `E3D_V6_APPROX`, `Fan_3010_APPROX`, `Fan_5015_APPROX`, `MK8_Extruder_APPROX`, `Motor_RearCap_APPROX` (2×), `LCD2004_PCB_APPROX`, `MeanWell_SE450_12` (datasheet envelope), `M5x10/M5x8/M3x10/M3x16/M3x30_SHCS`. (Plus unused `z_rod_block_APPROX.sc`.)
- **Open Physical Measurements (`EST`):** Front-rail inner face to heated-bed front edge (`35.75 mm EST`), actual MK3 bed outer size (`200×200×3 mm EST`), compressed bed leveling spring height (`bed_z + 25 mm EST`), `leadscrew_l = 300 mm EST`, `x_rod_l = 358 mm EST`, `frame_w = 380 mm` (Option A), vertical mount Z of extruder (`205 mm`) & RAMPS (`235 mm`).

---

## 7. Stale Legacy Documentation Corrections (Originals Untouched)
- `Assembly.md` / `Verification.md`: Listed impossible `340×343×350` outer frame with `340 mm` X cuts → resolved as Option A **`380×343×350`** bare outer envelope.
- `Verification.md`: Z rod (`23.75 mm` from rear rail) vs leadscrew (`22.50 mm`) Y mismatch coexists cleanly because of the **side-mounted `Z_Carriage`** layout (`z_rod_x_off = 99.5 mm`).
- `Assembly.md`: Confirmed **8 mm X rods** with `XY_Joiner_8mm_v1.1.stl` (not 10 mm) and **285 mm bed side rails** (not 265 mm).
- `build_as_built_cad.py`: Corrected XY motor L/R placement & parallel CoreXY belt paths, rear-right shared column for Extruder (`+X`) + RAMPS (`+Y`), bottom-left Y rail PSU centered at `Y = 171.5 mm`, and right Z-rod Z-endstop (`Z_Endstop_Holder_APPROX`).

---

## 8. Restructuring Survival Guide & SolidCraft 0.76.0 Playbook

### CRITICAL WARNING BEFORE RESTRUCTURING FOLDERS
1. **`HyperCube_AsBuilt.sc` stores absolute file paths in `links`!**
   - Every linked part (`CAD_Assembly\printed_parts\*.sc`, `CAD_Assembly\vitamins\*.sc`, and `HyperCube_Z_Carriage_Printed_Bushing.sc`) is cached inside `HyperCube_AsBuilt.sc` (so the `.sc` file will still open and render even if files move!), **BUT** updating links or rebuilding from `stage6_final_v9.json` will expect the old paths until updated.
   - **Recommended restructure workflow:** After moving files to the new folder structure, either (a) relink inside SolidCraft / update paths in a copy of `stage6_final_v9.json` and re-run `solidcraft-cli run`, OR (b) copy `stage6_final_v9.json` into the repo's scripts folder and update its path prefix (`CAD_Assembly\...` and `HyperCube_Z_Carriage_Printed_Bushing.sc`) with one search-and-replace!
2. **Keep `HyperCube_AsBuilt.sc`, `HyperCube_AsBuilt.step`, `HyperCube_Redesigned_Z_Bushing.step`, and `README_APPROX_AND_OPEN.md` together** so version correspondence stays clear.

### Hard-Won SolidCraft 0.76.0 CLI & Kernel Gotchas (Save Hours Later!)
1. **ALWAYS save `.sc` with `file.save` inside the script — NEVER `solidcraft-cli run --out foo.sc`!**
   - `--out` writes **uncompressed pretty-printed JSON** (`405.8 MB`, triggering SolidCraft's `256 MB` file-size error!), whereas `file.save` writes standard **ZIP-compressed `.sc`** (`38.3 MB`, 10.6× smaller!).
2. **`solidcraft-cli run` syntax:** Takes the script path as a **positional argument** (`solidcraft-cli run --in model.sc script.json --keep-plugin-approvals`), NOT `--script`.
3. **`route.create` syntax:**
   - **Round cable:** Top-level `"od": 4.0` (NO `"section"` object!), every anchor needs `"occurrence"` and `"point"`, plus `"corner_radius": R` on `route.body`.
   - **Flat ribbon:** `"section": {"kind": "ribbon", "width": W, "thickness": T}`, `normal` on first anchor (omit `normal` on last anchor if multi-plane bends trigger the >50-section twist error), `"round": true, "radius": R` on interior corners.
4. **Fast interference checks:** `inspect.interference` does NOT take `exclude_components`; use `timeline.suppress` on `RAMPS_14_Mega` in a read-only run + `exclude_pairs: [["Z_Nut_Mount:1", "Z_T8_Brass_Nut:1"]]` (drops runtime from >240 s timeout to ~10–60 s with `budget_exceeded: false`).
5. **Reopening STEP files:** `file.import` requires an importer plugin; instead open STEP directly with `solidcraft-cli eval file.step` and `solidcraft-cli snapshot file.step --out verify.png`.
6. **Rotation matrices:** SolidCraft validates `|RᵀR - I| < 1e-9`. Always write full 16-digit trig values (e.g. `cos(1.0) = 0.5403023058681398`, `sin(1.0) = 0.8414709848078965`), never 4-digit rounded floats.
7. **Parametric dimensionless ratios:** `parameters.add` treats bare numeric strings like `"0.90"` as `0.90 mm` unless unitless; inline dimensionless multipliers (e.g. `rod_d * 0.90`) inside expressions to avoid `length^4` unit errors.
8. **PowerShell 5.1 traps:** No `&&`/`||`; always write JSON with `[System.IO.File]::WriteAllText($path, $str, (New-Object System.Text.UTF8Encoding $false))` (UTF-8 without BOM); escape quotes inside `--camera` JSON (`\"`); PowerShell variables are case-insensitive (`$scr` and `$scR` collide!); `.NET 4.8` lacks `[Math]::Hypot` (use `[Math]::Sqrt`).
