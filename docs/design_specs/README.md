# Design Specs — HyperCube Reforged (`34` Parts)

Measurement-backed CAD rebuild specifications produced by **`Vernier`** so an AI agent or human designer can remodel every HyperCube STL into a **clean, native, editable parametric SolidCraft `.sc` part** without guessing dimensions.

> [!NOTE]
> Every spec embeds a **dimensioned 4-view orthographic + hatched Section A–A drawing** and a **dual-angle solid shaded isometric render** inside `docs/design_specs/images/` (`68` PNGs total). No existing files or `.sc` models were modified.

## Skipped STLs (`18` of `52` total STLs in repo)
- **Exact SHA-256 duplicate (1):** `archive/duplicates/2020-extrusion-corner-bracket-guides-rotated_M4.stl` (identical to `original/community/2020-extrusion-corner-bracket-guides-rotated_M4.stl`).
- **Exports from existing parametric `.sc`/`.scad` models (17):**
  - `exports/stl/z_bushing/` (`2` STLs from `HyperCube_Z_Carriage_Printed_Bushing.sc`)
  - `exports/stl/fit_test/` (`2` STLs from `HyperCube_Z_Bushing_Fit_Test_Ring.sc`)
  - `references/compliant_bushing_mit/stl/` (`13` STLs from MIT `jxy1_scs_compliant_bushing.scad` / `.sc`)

## Parts Index (`34` Specs — Holes / Cradles = Detected Slice Loops / Partial Cylinders)

| # | Spec | ID | Group | BBox (mm) | WT | H/C | Existing `.sc` | Primary Open Question |
|---:|---|---|---|---|---|---:|---|---|
| 1 | [`X_Carriage_v1.2.md`](X_Carriage_v1.2.md) | `XY-009` | Active/Legacy (conv. `.sc`) | `63.5×80.0×16.8` | Yes | `40/18` | `cad/as_built/printed_parts/X_Carriage_v1.2.sc` | Verify exact X-bearing type installed on the physical printer (`4× LM8UU` vs `2× Dual_bushing_holder`). |
| 2 | [`E3D_mount_v1.1.md`](E3D_mount_v1.1.md) | `HE-001` | Active/Legacy (conv. `.sc`) | `45.0×84.5×32.5` | Yes | `31/6` | `cad/as_built/printed_parts/E3D_mount_v1.1.sc` | Verify heatsink fan size (`3010` vs `4020`) and exact clearance to `5015` blower arm. |
| 3 | [`XY_Joiner_8mm_v1.1.md`](XY_Joiner_8mm_v1.1.md) | `XY-004-8MM` | Active/Legacy (conv. `.sc`) | `40.0×68.0×39.0` | Yes | `13/8` | `cad/as_built/printed_parts/XY_Joiner_8mm_v1.1.sc` | Resolve `1.00 mm` belt-plane gap vs `XY_Idler` (`13.00 mm` vs `14.00 mm`). |
| 4 | [`Z_nut_mount_v1.1.md`](Z_nut_mount_v1.1.md) | `Z-005` | Active/Legacy (conv. `.sc`) | `42.0×47.0×25.0` | Yes | `8/0` | `cad/as_built/printed_parts/Z_nut_mount_v1.1.sc` | Verify exact `M3` bolt length into brass nut (with or without nuts beneath). |
| 5 | [`2020_Extruder_Motor_Mount.md`](2020_Extruder_Motor_Mount.md) | `HE-005-ALT` | Active/Legacy (conv. `.sc`) | `86.0×41.0×45.0` | Yes | `7/2` | `cad/as_built/printed_parts/2020_Extruder_Motor_Mount.sc` | Measure exact physical vertical mounting Z on rear-right column (`205 mm EST`). |
| 6 | [`Z_Motor_v1.1.md`](Z_Motor_v1.1.md) | `Z-004` | Active/Legacy (conv. `.sc`) | `79.0×64.0×25.0` | Yes | `8/4` | `cad/as_built/printed_parts/Z_Motor_v1.1.sc` | Verify vertical height / clearance under coupler (`5×8 mm`) on user's printer. |
| 7 | [`XY_Idler.md`](XY_Idler.md) | `XY-003` | Active/Legacy (conv. `.sc`) | `15.8×28.0×34.0` | Yes | `3/0` | `cad/as_built/printed_parts/XY_Idler.sc` | Verify whether future parametric `XY_Idler` + `XY_Joiner` should standardize on `14.00 mm` belt-plane spacing. |
| 8 | [`XY_Motor_left.md`](XY_Motor_left.md) | `XY-001` | Active/Legacy (conv. `.sc`) | `70.0×54.0×31.0` | Yes | `8/4` | `cad/as_built/printed_parts/XY_Motor_left.sc` | Verify identity & exact height of rear brass cap on left XY motor (`12 mm EST`). |
| 9 | [`XY_Motor_right.md`](XY_Motor_right.md) | `XY-002` | Active/Legacy (conv. `.sc`) | `70.0×54.0×31.0` | Yes | `8/4` | `cad/as_built/printed_parts/XY_Motor_right.sc` | Consider unifying `XY_Motor_left` & `XY_Motor_right` into one parametric model with `hand` and `belt_plane` parameters. |
| 10 | [`Z_Carriage_v1.1.md`](Z_Carriage_v1.1.md) | `Z-001` | Active/Legacy (conv. `.sc`) | `42.0×63.0×12.0` | Yes | `7/18` | `cad/as_built/printed_parts/Z_Carriage_v1.1.sc` | Minor `0.25 mm` clamp-hole Y asymmetry (`-72.75` vs `-43.50` around `-58.00`) — symmetrize in any parametric rebuild. |
| 11 | [`E3D_clamp.md`](E3D_clamp.md) | `HE-002` | Active/Legacy (conv. `.sc`) | `38.0×12.0×11.8` | Yes | `4/6` | `cad/as_built/printed_parts/E3D_clamp.sc` | Verify exact clamp screw length (`M3×16` in assembly vs `M3×25` in older `Assembly.md`). |
| 12 | [`Y_Shaft_Clamp_Left_Motor.md`](Y_Shaft_Clamp_Left_Motor.md) | `XY-007` | Active/Legacy (conv. `.sc`) | `40.2×17.1×8.0` | Yes | `3/4` | `cad/as_built/printed_parts/Y_Shaft_Clamp_Left_Motor.sc` | No open issues. |
| 13 | [`Y_Shaft_Clamp.md`](Y_Shaft_Clamp.md) | `XY-006` | Active/Legacy (conv. `.sc`) | `34.0×17.1×8.0` | Yes | `3/4` | `cad/as_built/printed_parts/Y_Shaft_Clamp.sc` | Verify rod center height above top 2020 face matches `y_rod_z = frame_h - 68 mm`. |
| 14 | [`RAMPS_mount.md`](RAMPS_mount.md) | `EL-RAMPS-MNT` | Active/Legacy (conv. `.sc`) | `62.3×116.0×20.5` | Yes | `14/0` | `cad/as_built/printed_parts/RAMPS_mount.sc` | Verify upstream source/license. |
| 15 | [`XY_Clamp_v1.1.md`](XY_Clamp_v1.1.md) | `XY-005` | Active/Legacy (conv. `.sc`) | `40.0×29.0×10.0` | Yes | `4/2` | `cad/as_built/printed_parts/XY_Clamp_v1.1.sc` | Verify whether `40 mm` length clamping `45 mm` `LM8LUU` leaves `2.5 mm` overhang per end (confirmed intentional in `HyperCube_AsBuilt.sc`). |
| 16 | [`Z_Shaft_Clamp_v1.2.md`](Z_Shaft_Clamp_v1.2.md) | `Z-006` | Active/Legacy (conv. `.sc`) | `18.5×53.0×25.0` | Yes | `3/3` | `cad/as_built/printed_parts/Z_Shaft_Clamp_v1.2.sc` | Verify exact Z rod cut length (`400 mm EST`, protrudes ~50–70 mm above top rail). |
| 17 | [`X_Carriage_beltclamp.md`](X_Carriage_beltclamp.md) | `XY-010` | Active/Legacy (conv. `.sc`) | `6.0×32.0×2.5` | Yes | `3/0` | `cad/as_built/printed_parts/X_Carriage_beltclamp.sc` | No open issues. |
| 18 | [`RepRapDiscount_Smart_Controller_mount.md`](RepRapDiscount_Smart_Controller_mount.md) | `EL-LCD-MNT` | Active/Legacy (conv. `.sc`) | `25.7×79.6×10.0` | Yes | `5/0` | `cad/as_built/printed_parts/RepRapDiscount_LCD_mount.sc` | Verify upstream source/license. |
| 19 | [`EndStopNano_8mm.md`](EndStopNano_8mm.md) | `XY-008-ALT` | Active/Legacy (conv. `.sc`) | `18.0×17.5×14.0` | Yes | `0/2` | `cad/as_built/printed_parts/EndStopNano_8mm.sc` | Verify upstream source/license for `EndStopNano_8mm.stl` / `enstopmicroswitch12mm.scad`. |
| 20 | [`Bed_Support_v1.1.md`](Bed_Support_v1.1.md) | `BED-001` | Active/Legacy (conv. `.sc`) | `40.0×25.0×10.0` | Yes | `2/0` | `cad/as_built/printed_parts/Bed_Support_v1.1.sc` | Confirm exact physical bed plate dimensions (`200×200` vs `214×214 mm`) and spring height (`+25 mm EST`). |
| 21 | [`Z_Carriage_clamp_v1.1.md`](Z_Carriage_clamp_v1.1.md) | `Z-002` | Active/Legacy (conv. `.sc`) | `32.0×13.5×12.0` | Yes | `2/2` | `cad/as_built/printed_parts/Z_Carriage_clamp_v1.1.sc` | No open issues; superseded by `Z-003`. |
| 22 | [`3-way-2020.md`](3-way-2020.md) | `FRM-BRK-OUT` | Active/Legacy (conv. `.sc`) | `55.0×55.0×55.0` | Yes | `7/13` | `cad/as_built/printed_parts/3-way-2020.sc` | Verify upstream source/license. |
| 23 | [`2020-extrusion-corner-bracket-guides-rotated_M4.md`](2020-extrusion-corner-bracket-guides-rotated_M4.md) | `FRM-BRK-BED` | Active/Legacy (conv. `.sc`) | `25.5×18.0×16.6` | Yes | `5/0` | `cad/as_built/printed_parts/Bed_Corner_Bracket_M4.sc` | Verify exact M4 hole center distance from corner on the de-rotated `.sc` (cross-check against `Bed_Corner_Bracket_M4.sc` when rebuilding). |
| 24 | [`Dual_bushing_holder.md`](Dual_bushing_holder.md) | `XY-011` | Archived (conv. `.sc`) | `29.0×15.0×40.0` | Yes | `4/4` | `archive/unused_cad/Dual_bushing_holder.sc` | Confirm whether physical printer uses `4× LM8UU` or printed 8 mm bushings. |
| 25 | [`Bowden_Motor_v1.1.md`](Bowden_Motor_v1.1.md) | `HE-005` | Mesh-only (no `.sc`) | `62.0×47.0×16.0` | **No** | `34/10` | `*(none — mesh-only)*` | Low priority — superseded by metal MK8 extruder (`HE-005-ALT`). |
| 26 | [`XY_Joiner_v1.1.md`](XY_Joiner_v1.1.md) | `XY-004` | Mesh-only (no `.sc`) | `40.0×68.0×39.0` | Yes | `13/16` | `*(none — mesh-only)*` | Verify whether future web configurator should unify `XY_Joiner_v1.1` and `XY_Joiner_8mm_v1.1` into one parametric `XY_Joiner.sc` with `x_rod_d` selector (recommended). |
| 27 | [`Spool_Axle_Clamp.md`](Spool_Axle_Clamp.md) | `HE-008` | Mesh-only (no `.sc`) | `20.0×40.0×17.9` | Yes | `4/4` | `*(none — mesh-only)*` | Confirm if needed in web configurator. |
| 28 | [`E3D_sensor_mount_v1.2.md`](E3D_sensor_mount_v1.2.md) | `HE-003` | Mesh-only (no `.sc`) | `16.2×31.1×13.0` | Yes | `3/4` | `*(none — mesh-only)*` | Define standardized swappable probe interface in the upcoming probe retrofit. |
| 29 | [`Z_EndStop_v1.2.md`](Z_EndStop_v1.2.md) | `Z-007` | Mesh-only (no `.sc`) | `40.0×16.0×21.9` | Yes | `5/4` | `*(none — mesh-only)*` | Low priority — `Z_Endstop_Holder_APPROX.sc` already models the user's installed part parametrically. |
| 30 | [`Bowden_Knob.md`](Bowden_Knob.md) | `HE-007` | Mesh-only (no `.sc`) | `15.0×15.0×9.0` | Yes | `5/0` | `*(none — mesh-only)*` | Low priority. |
| 31 | [`Fan_Duct_v1.2.md`](Fan_Duct_v1.2.md) | `HE-004` | Mesh-only (no `.sc`) | `34.0×58.0×14.8` | Yes | `15/0` | `*(none — mesh-only)*` | Check why orthogonal slices detected internal duct cross-sections as `holes=15` — use the 4-view drawing & Section A–A to inspect internal air channel shape. |
| 32 | [`Y_EndStop.md`](Y_EndStop.md) | `XY-008` | Mesh-only (no `.sc`) | `24.0×11.4×5.0` | Yes | `2/2` | `*(none — mesh-only)*` | Low priority. |
| 33 | [`Bowden_Idler.md`](Bowden_Idler.md) | `HE-006` | Mesh-only (no `.sc`) | `12.6×39.2×15.0` | Yes | `3/1` | `*(none — mesh-only)*` | Low priority. |
| 34 | [`Z_EndStop_Adjust_v1.1.md`](Z_EndStop_Adjust_v1.1.md) | `Z-008` | Mesh-only (no `.sc`) | `20.0×23.0×20.0` | Yes | `3/0` | `*(none — mesh-only)*` | Confirm whether user wants an adjustable M3 trigger screw when moving to `Redesigned_Z_Bushing`. |

## Cross-Spec Issues & Priority Findings
1. **Unify duplicate parametric families** when rebuilding in SolidCraft:
   - `XY_Joiner_8mm_v1.1` + `XY_Joiner_v1.1` → single `XY_Joiner.sc` (`x_rod_d = 8 / 10 mm`).
   - `XY_Motor_left` + `XY_Motor_right` → single `XY_Motor_Mount.sc` (`hand`, `belt_plane_offset`).
   - `Y_Shaft_Clamp` + `Y_Shaft_Clamp_Left_Motor` → single `Y_Shaft_Clamp.sc` (independent left/right ear lengths).
   - `EndStopNano_8mm` + `Z_Endstop_Holder_APPROX.sc` → single `Rod_Endstop_Holder.sc` (`rod_d = 8 / 10 / 12 mm`).
2. **Belt-plane mismatch (`1.00 mm`):** `XY_Idler` has `14.00 mm` slot spacing vs `XY_Joiner` `13.00 mm` (and `0.707 mm³` `F623ZZ` flange graze). Standardize during parametric rebuild.
3. **Non-watertight mesh:** `Bowden_Motor_v1.1.stl` has `4` non-manifold edges (superseded on user's printer by `2020_Extruder_Motor_Mount`).
4. **Rotated STL:** `2020-extrusion-corner-bracket-guides-rotated_M4.stl` is tilted `45°` in XZ; `Bed_Corner_Bracket_M4.sc` is the de-rotated version.
5. **Pre-existing doc typo noted (untouched per read-only rule):** `docs/parts/*.md` contains stale `references/photos/original/tech2c/stl/...` photo paths; all specs in `docs/design_specs/` link directly to the verified `references/photos/tech2c_original/...` paths.
