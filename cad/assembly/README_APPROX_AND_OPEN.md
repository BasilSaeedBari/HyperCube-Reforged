# HyperCube As-Built SolidCraft Assembly — APPROX, EST, Overlaps & Open Measurements

Editable parametric SolidCraft assembly of the as-built HyperCube CoreXY 3D printer, verified against user measurements, original cad/hardware/sources/STL geometry, and build photos (`references/photos/my_printer/`). No original source files (`original/tech2c/stl/`, `cad/hardware/sources/`, `docs/*.md`, `references/printrbot_play/`, or root `.sc`/`.step` files) were overwritten.

---

## 1. Deliverables & Directory Layout

| Deliverable | Path | Size / Bodies | Notes |
|---|---|---|---|
| **Master SolidCraft Assembly** | `cad/assembly/HyperCube_AsBuilt.sc` | 13.63 MB (relinked to native parametric `.sc`; pre-relink mesh backup `34.12 MB` in `archive/assembly/HyperCube_AsBuilt_converted_meshes.sc`) | Active config: `As_Built`; all `23` printed parts relinked to `cad/parametric/*.sc` (`49/49` links found, `0` broken route anchors, `0` config failures); `frame_w=380`, `frame_d=343`, `frame_h=350` |
| **STEP Export — As-Built** | `cad/assembly/HyperCube_AsBuilt.step` | 136.3 MB · 614/614 bodies verified on reopen *(pre-relink snapshot; STEP regeneration deferred until final publish — use `.sc` files during active design)* | Reopened & rendered in `screenshots/07_step_asbuilt_verify.png` |
| **STEP Export — Redesigned Z** | `cad/assembly/HyperCube_Redesigned_Z_Bushing.step` | 131.2 MB · 608/608 bodies verified on reopen *(pre-relink snapshot; STEP regeneration deferred until final publish — use `.sc` files during active design)* | Reopened & rendered in `screenshots/07_step_redesign_verify.png` |
| **Native Parametric Printed Parts (`.sc`)** | `cad/parametric/` & `cad/parametric/optional/` | 31 native parametric `.sc` files covering all 34 queued parts | Linked directly by `HyperCube_AsBuilt.sc` (`23` active components with multi-config rows pinned); real-printer filament colors applied at assembly component level |
| **Legacy Converted-Mesh Printed Parts (`.sc`)** | `cad/as_built/printed_parts/` | 25 converted STLs + 1 native parametric `.sc` (`Z_Endstop_Holder_APPROX.sc`) | Preserved untouched for reference; `Z_Endstop_Holder_APPROX.sc` remains linked directly |
| **Hardware Vitamins (`.sc`)** | `cad/hardware/vitamins/` | 21 linked parts | Motors, bearings, pulleys, fasteners, PSU, RAMPS, hotend, fans, microswitch |
| **Verification Screenshots** | `cad/assembly/screenshots/` | 37 PNG renders (`01_*` through `07_*`) | Subassembly checks, travel limits, parameter tests, STEP verification |
| **Archived User Sources** | `original/community/` | `XY_Joiner_8mm_v1.1.stl`, `enstopmicroswitch12mm.scad` | User-supplied files archived read-only |

### Master Parameters (`HyperCube_AsBuilt.sc`)
All 15 extrusions (`techsquid-extrusions`, 2020 T-slot 6 mm), smooth rods, belt anchors, mounts, and dependent subassemblies are driven by top-level parameters:

- `frame_w = 380 mm`, `frame_d = 343 mm`, `frame_h = 350 mm`, `ext_size = 20 mm`
- `bed_side_l = 285 mm`, `bed_cross_l = 135 mm`, `bed_w = 200 mm`, `bed_d = 200 mm`, `bed_t = 3 mm`, `bed_z = 185 mm`
- `x_rod_d = 8 mm`, `x_rod_l = frame_w - 22 mm` (`358 mm`), `y_rod_d = 8 mm`, `y_rod_l = frame_d - 2 * ext_size` (`303 mm`), `z_rod_d = 12 mm`, `z_rod_l = 400 mm`
- `leadscrew_d = 8 mm`, `leadscrew_l = 300 mm`
- Parametric resize verified cleanly at `frame_w = 340 mm`, `380 mm`, and `420 mm` (zero detached parts; belts follow automatically).

### Configurations
- **`As_Built`** (default active): Uses legacy `2× Z_Carriage_v1.1` + `4× Z_Carriage_clamp_v1.1` + `2× LM12LUU` (`Z_Carriage_AsBuilt_Group:1`, occ `100` active; `Z_Carriage_Redesign_Group:1`, occ `116` suppressed).
- **`Redesigned_Z_Bushing`**: Uses `2×` linked root `cad/retrofits/z_bushing/HyperCube_Z_Carriage_Printed_Bushing.sc` (`Z_Carriage_Redesign_Group:1`, occ `116` active; occ `100` suppressed).
  - **Z-Endstop height note:** At nominal `bed_z = 185.0 mm`, `Z_Carriage_v1.1` top is `Z = 216.50 mm`, whereas `HyperCube_Z_Carriage_Printed_Bushing` top is `Z = 207.50 mm` (**9.00 mm lower**). When switching physically to `Redesigned_Z_Bushing`, slide `Z_Endstop_Holder_APPROX` down by `9.00 mm` on the right 12 mm Z rod (holder `Z = 227.80..241.80 mm`, switch click at `Z = 225.60 mm`).

---

## 2. Complete List of `APPROX` Parts

No manufacturer STEP/STL existed for these parts, so clean manifold SolidCraft solids were built from datasheets, photos, or the user's OpenSCAD script:

| Part / Occurrence | File | Description & Basis |
|---|---|---|
| **`Z_Endstop_Holder_APPROX`** | `cad/as_built/printed_parts/Z_Endstop_Holder_APPROX.sc` | **100% parametric SolidCraft remodel** of user's `enstopmicroswitch12mm.scad` (`rod_d=12 mm`, `rod_clearance=0.10 mm`, `switch_w=13.20 mm`, `part_height=14.0 mm`). Mounted on **right 12 mm Z rod** (`Z = 236.80..250.80 mm`) near RAMPS. |
| **`Z_Endstop_Microswitch_APPROX`** | `cad/hardware/vitamins/microswitch_submini_APPROX.sc` | Subminiature roller/lever microswitch (`12.8 × 5.8 × 6.5 mm` body, 3 pins, plunger, lever; 6 closed bodies). Lever bottom at `Z = 234.50..234.90 mm` clicks right as nozzle meets bed at `Z_Bed_Slide = +18.10 mm`. |
| **`E3D_V6` (replaced `E3D_V6_APPROX`)** | `cad/hardware/vitamins/e3d_v6_hotend.sc` | **Upgraded to `REF` STEP assembly** from `references/e3d v6 (SolidCraft)/e3d v6.sc` (`7` closed solids: 11-fin heatsink, heatbreak, heater block oriented to real printer photo with clamp slot `-Y` / heater+thermistor `+X`, 0.4 mm brass nozzle, blue clip-on fan shroud, 3010 fan frame + 7-blade impeller; nozzle tip at **`Z = 227.00 mm`**, `-1.10 mm` vs legacy `228.10 mm`). Only the top `Bowden_Collet_APPROX` / `Bowden_Collet_Clip_APPROX` (`Z = 288.30..299.30 mm`) remain `APPROX`; heater cartridge & thermistor leads omitted. Legacy `e3d_v6_hotend_APPROX.sc` kept intact; CC0-1.0 EA3D 4-part fallback kept in `cad/hardware/vitamins/e3d_v6/`. Source: GrabCAD [E3D V6 Hotend](https://grabcad.com/library/e3d-v6-hotend-3/details?folder_id=3904724) (open-source community CAD). |
| **`Fan_3010_APPROX` *(suppressed)*** | `cad/hardware/vitamins/fan_3010_APPROX.sc` | Suppressed in both `As_Built` and `Redesigned_Z_Bushing` (`occ 229`) because `cad/hardware/vitamins/e3d_v6_hotend.sc` now includes the contoured E3D clip-on shroud and 3010 fan. Legacy file kept intact. |
| **`Fan_5015_APPROX`** | `cad/hardware/vitamins/fan_5015_APPROX.sc` | 50×50×15 mm radial part-cooling blower mounted on `X_Carriage_v1.2`. |
| **`MK8_Extruder_APPROX`** | `cad/hardware/vitamins/mk8_extruder_APPROX.sc` | Aluminum/red MK8 Bowden extruder block with Ø5.5 mm shaft bore, outward spring lever (`+X`), and brass PC4-M6 fitting at top. |
| **`XY_L_RearCap_APPROX` & `Extruder_RearCap_APPROX`** | `cad/hardware/vitamins/motor_rear_cap_APPROX.sc` | Brass-colored rear damper/cap (`Ø36 × 12 mm`) observed on left XY motor and extruder NEMA 17 in `references/photos/my_printer/`. |
| **`LCD2004_PCB_APPROX`** | `cad/hardware/vitamins/lcd2004_pcb_APPROX.sc` | RepRapDiscount Smart Controller 2004 PCB (`150 × 55 mm`), blue screen bezel, and encoder knob tilted at `32.7°` (`1.0 rad` mount angle). |
| **`MeanWell_SE450_12`** *(simplified enclosure)* | `cad/hardware/vitamins/meanwell_se450_12.sc` | MeanWell SE-450-12 envelope (`225 × 124 × 50 mm`) with terminal recess and M4 mounting holes from official datasheet. |
| **`M5x10 / M5x8 / M3x10 / M3x16 / M3x30 SHCS`** | `cad/hardware/vitamins/m*x*_shcs.sc` | Simplified socket-head cap screws (cylinder head + unthreaded shank at minor/clearance diameter: `Ø4.8 mm` for M5, `Ø2.45 mm` for M3). 37 functional bolts placed. |
| **`z_rod_block_APPROX.sc`** *(unused/superseded)* | `archive/unused_cad/z_rod_block_APPROX.sc` | Early Stage 2 placeholder on the left Z rod; **removed from assembly** and replaced by `Z_Endstop_Holder_APPROX` on the right Z rod. |

---

## 3. `EST` Items & Open Physical Measurements

| Item | Current Value (`EST`) | Status / Action Needed on Real Machine |
|---|---|---|
| **Front-rail inner face to bed front edge (`Bed_Plate_MK3_EST`)** | `35.75 mm` (`Y_bed = 55.75..255.75 mm`) | **Left blank by user (`[__ mm]`) — kept as `EST`.** Measure on physical printer from front 2020 rail inner face (`Y = 20 mm`) to heated bed front edge (`Y_bed_front`), then update bed Y position. Likely ~12–13 mm farther forward (`~23 mm` from front rail) to recover rear Y nozzle reach. |
| **Bed plate actual outer dimensions (`bed_w × bed_d`)** | `200 × 200 × 3 mm` (`EST`) | Standard MK3 PCB is `214 × 214 mm` outer / `200 × 200 mm` printable; modeled as `200 × 200 mm` printable zone centered on bed rails. |
| **Bed vertical height offset above bed 2020 rails** | `+25.0 mm` top (`bed_z + 25 = 210.0 mm`, `EST`) | Assumes 10 mm rail half-height + 12 mm leveling spring/support + 3 mm plate. Verify compressed spring height to confirm exact `Z_Endstop_Holder_APPROX` clamp height on the right Z rod. |
| **T8 Leadscrew cut length (`leadscrew_l`)** | `300 mm` (`EST`) | Verify physical cut length (top currently reaches `Z = 337 mm`, clear of top X rail). |
| **X smooth rod exact cut length (`x_rod_l`)** | `frame_w - 22 = 358 mm` (`EST`) | Spans `XY_Joiner_8mm_v1.1` rod sockets (`19 mm` bore depth per side). Verify physical length if frame width is re-measured. |
| **Bare 2020 frame outer width (`frame_w`)** | `380 mm` (Option A approved) | Derived from `340 mm` X cut + `2 × 20 mm` columns. Easily edited via master parameter `frame_w` if tape measure shows `340 mm` outer instead. |
| **Extruder & RAMPS vertical mounting Z on rear-right column** | Extruder center `Z = 205 mm`; RAMPS mount top `Z = 235 mm` (`EST`) | Matched visually to `references/photos/my_printer/` photos; adjust if exact T-nut height from bottom rail is measured. |

---

## 4. Nozzle Reach vs. Heated Bed & Travel Limits

| Axis / Check | Bed Bounds | Nozzle Reach (Current Limits) | Notes |
|---|---|---|---|
| **X Axis (`X_Carriage_Slide = [-98, +100] mm`)** | `X = 90.00..290.00 mm` (`200 mm`) | **`X = 92.00..290.00 mm` (`198 mm`)** | Moving `X_EndStop_Nano` `3 mm` left to `y_rod_x_l + 47 mm` (`X = 50.0..64.0 mm`) keeps it fully clipped onto the bare 8 mm X rod with `+1.0 mm` clearance to `XY_Joiner_8mm_L` (`X_max = 49.0 mm`) and recovers 3 mm of X travel (from `95..290` to `92..290 mm`). Driving to `-100 mm` depresses the endstop body by 2 mm (`37.0 mm³` contact), so `-98 mm` is the exact collision-free switch-touch limit. |
| **Y Axis (`Y_Gantry_Slide = [-80, +115] mm`)** | `Y = 55.75..255.75 mm` (`200 mm`, `EST`) | **`Y = 44.75..239.75 mm` (`195 mm`)** | Hard-stop travel is `Y = 43.25..242.25 mm` (`199 mm`). Rear `16.0 mm` of `Bed_Plate_MK3_EST` is unreachable primarily because `Bed_Plate_MK3_EST` sits ~12–13 mm too far back (`Y_front = 55.75` leaves `11.0 mm` wasted front overtravel before the bed). Re-check once physical front-rail-to-bed distance is measured. |
| **Z Axis (`Z_Leadscrew_Rev`, `8 mm/rev`)** | Bed top at nominal: `210.00 mm` → at Z-home (`+814.5°` = `+18.10 mm`): **`228.10 mm`** | Nozzle tip: **`228.10 mm`** (`0.00 mm` exact touch) | At Z-home (`+18.10 mm`), `Z_Carriage_v1.1` top (`234.60 mm`) meets `Z_Endstop_Microswitch_APPROX` lever (`234.50..234.90 mm`). |

---

## 5. Final Verification, Known Overlaps, Exclusions & Unchecked Models

### Configuration Rebuild & STEP Round-Trip Verification
- **`config.rebuild_all`:** `failed = 0`, `matches = true` across both `As_Built` and `Redesigned_Z_Bushing`.
- **`HyperCube_AsBuilt.step` reopened in SolidCraft:** `614 / 614` bodies present (`vol = 3,804,673.5 mm³`, `mass = 6691.3 g`, `0` missing bodies).
- **`HyperCube_Redesigned_Z_Bushing.step` reopened in SolidCraft:** `608 / 608` bodies present (`vol = 3,781,222.9 mm³`, `mass = 6661.1 g`, `0` missing bodies).
- **All 37 fasteners (`Fasteners_Hardware` + `X_Carriage_Hotend`):** **`0.000 mm³` interference (`0` collisions).**
- **All 6 cable/Bowden routes (`Bowden_PTFE_Tube`, `Cable_Z_Endstop`, `Cable_Hotend_Harness`, `Cable_LCD_Ribbon_1`, `Cable_PSU_12V_Red`, `Cable_PSU_12V_Black`):** **`0.000 mm³` interference (`0` collisions, `0` unchecked).**

### Unchecked Model: `RAMPS_14_Mega` (`cad/hardware/vitamins/ramps14.sc`)
- Imported directly from `cad/hardware/vitamins/ramps14.sc` (`438` bodies total, of which **`166` are open/non-manifold shells** with pre-existing SMLib edge/tolerance warnings on `Arduino-Mega`, `Solid1`, and `Solid11`, plus internal SMD/pin-header overlaps inside the board subassembly).
- **Excluded from automated boolean interference checks** (`RAMPS_14_Mega` suppressed during full-assembly boolean checks) to avoid 4+ minute kernel timeouts and false internal pin reports.
- **Manually verified visually & by bounding box:** Mounted flush on `RAMPS_Mount` standoffs with clear separation from `Rail_2020_Z:4`, `Extruder_Mount`, `Z_Rod_R`, and all cables. All 438 bodies still export and reopen in both STEP files (`166` open bodies skipped by mass/volume calculation as expected, all visible in renders).

### Known Overlaps (Intentional Contact / Legacy STL Artifacts — Kept Without Moving Parts)

| Pair | Volume | Classification / Reason |
|---|---|---|
| `Belt_Upper_GREEN_Body ↔ GT2_Pulley_L` | `22.82 mm³` | **Intentional GT2 tooth engagement** (smooth 1.38 mm ribbon wrapped on pitch diameter of toothed 20T pulley). |
| `Belt_Lower_BLACK_Body ↔ GT2_Pulley_R` | `22.82 mm³` | **Intentional GT2 tooth engagement** (same as above). |
| `Belt_Lower_BLACK_Body ↔ X_Carriage_v1.2` | `4.34 mm³` | **Intentional belt-clamp grip** inside the toothed belt-clamp slot of `X_Carriage_v1.2`. |
| `XY_Joiner_8mm_v1.1 (L & R) ↔ F623ZZ_Idler (4 outer bearings)` | `0.707 mm³` each (`4×`) | **Legacy STL flange-lip graze** (`~0.15 mm` bearing flange edge touching the faceted idler pocket of `XY_Joiner_8mm_v1.1.stl`). |
| `Bed_Rail_Side:1 ↔ Bed_Corner_Bracket_M4:3` | `0.055 mm³` | **Faceted-STL tangent noise** where the converted bracket sits flush against the 2020 extrusion face. |

### Excluded & Kernel-Unchecked Pairs (Tangent-Face Boolean Limits)

| Pair | Status | Reason |
|---|---|---|
| `RAMPS_14_Mega` (`438` bodies / `166` open) | **Excluded** | Unchecked visual electronics model from `cad/hardware/vitamins/ramps14.sc` (see section above). |
| `Z_Nut_Mount:1 ↔ Z_T8_Brass_Nut:1` (`Fillet2`) | **Excluded / Unchecked** | Cylindrical/planar tangent contact between `Z_nut_mount_v1.1` converted mesh and imported `Fillet2` brass nut stalls SMLib boolean (>240 s). Verified concentric and seated flush visually and by coordinates. |
| `Z_Leadscrew_T8 ↔ Z_T8_Brass_Nut` (`Fillet2`) | **Clear / Thread bore** | Smooth 8 mm rod centered inside brass nut bore. |
| `Bed_Rail_Side:2 ↔ Bed_Corner_Brk:2`, `Bed_Rail_Cross ↔ Bed_Corner_Brk:1 & :4` (`3` pairs) | **Unchecked (SMLib tangent failure)** | Coplanar zero-clearance contact between converted STL bracket faces and 2020 T-slot rail faces. |
| `Z_LM12LUU (L & R) ↔ Z_Carriage_clamp_v1.1 (1..4)` (`4` pairs, `As_Built` only) | **Unchecked (SMLib tangent failure)** | Exact cylindrical Ø21 mm tangency between `LM12LUU` OD and `Z_Carriage_clamp_v1.1` saddle bore (`0` radial interference by coordinate math). Not present in `Redesigned_Z_Bushing`. |

---

## 6. Corrections to Stale Project Documentation (Originals Untouched)

Per instructions, `docs/Assembly.md`, `docs/Verification.md`, and `build_as_built_cad.py` were **not edited**; discrepancies discovered during modeling are recorded here:

1. **Frame outer envelope (`Assembly.md` / `Verification.md`):** Listed `340 × 343 × 350 mm` envelope alongside `340 mm` X cuts and `303 mm` Y cuts, which is geometrically impossible with 2020 columns. Resolved under approved **Option A**: full-height `350 mm` Z columns with `340 mm` X rails and `303 mm` Y rails butting between columns → **`380 × 343 × 350 mm`** bare outer envelope.
2. **Z rod vs. leadscrew Y offset (`Verification.md`):** `Z_Shaft_Clamp_v1.2` places Z rods `23.75 mm` from the rear rail inner face (`z_rod_y = 299.25 mm`), while `Z_Motor_v1.1` places the leadscrew `22.50 mm` from the rear rail inner face (`z_ls_y = 300.50 mm`) and `Z_nut_mount_v1.1` places the bed cross-rail rear face at `z_ls_y - 16 = 284.50 mm`. Both paths coexist cleanly because the **side-mounted `Z_Carriage`** layout (`z_rod_x_off = bed_cross_l/2 + 20 + 12 = 99.5 mm`) bolts carriages to the *outside faces* of the bed side rails rather than behind the cross-rail.
3. **X smooth rods & joiner (`Assembly.md`):** Listed both 10 mm and 8 mm X rods against a 10.30 mm bore. Confirmed **8 mm X rods** using the user-supplied `XY_Joiner_8mm_v1.1.stl` (right joiner flipped 180° around Y to match physical photos) and `XY_Clamp_v1.1.stl`.
4. **Bed side rail cut length (`Assembly.md`):** Conflicted between 285 mm and 265 mm. Confirmed **`285 mm`** (`bed_side_l = 285 mm`), giving `2.75 mm` clearance to the rear 2020 rail.
5. **XY motor mount placement & CoreXY belt path (`build_as_built_cad.py`):** `XY_Motor_left.sc` belongs on the left (`Z_top = y_rod_z - 7.5 = 274.50 mm`, concentric M5 with `Y_Shaft_Clamp_Left_Motor`) and `XY_Motor_right.sc` belongs on the right (`Z_top = y_rod_z - 19.5 = 262.50 mm`), with parallel X/Y CoreXY belt runs at `Z = 289.0 mm` (upper green) and `Z = 275.0 mm` (lower black).
6. **Electronics & Z endstop layout (`build_as_built_cad.py`):** Extruder (`+X` face) and RAMPS 1.4 (`+Y` face) share the **rear-right column**; MeanWell SE-450-12 mounts on the **bottom-left Y rail** (`Y = frame_d/2 = 171.5 mm` to clear both left 3-way corner brackets by `9.0 mm`); the white Z endstop holder (`Z_Endstop_Holder_APPROX`) mounts on the **right 12 mm Z rod** near RAMPS, not on the left rod.
