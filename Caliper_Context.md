# Caliper_Context.md — Complete Project Memory & Engineering Dump

- **Agent Name:** `Caliper`
- **Last Updated:** 2026-12-30 23:10 (+05:00)
- **Workspace Root (pre-restructure):** `D:\NextCloud\Documents\Jiddat3D\3DPrinting\HyperCubePartsRedesign`
- **Primary Mission:** Redesign the classic Tech2C HyperCube Z-axis carriage (`Original/Z_Carriage_v1.1.stl` + `2× Z_Carriage_clamp_v1.1.stl` + `LM12LUU` + `4× M3 bolts/nuts`) into a **single monolithic, fully parametric, top-loading 3D-printed IGUS-style PLA slip bushing + 2020 bed mount** in **SolidCraft**, then calibrate and verify real-world print tolerances and slicing settings.

---

## 1. Original HyperCube Hardware Interface Contract (Measured from Binary STLs)

Measured directly from the mesh triangles of `Original/Z_Carriage_v1.1.stl` (5,758 tris) and `Original/Z_Carriage_clamp_v1.1.stl` (1,398 tris), cross-checked against Tech2C's HyperCube reference photo (Thingiverse `1752766`):

| Feature | Original Measured Value | Drop-In Requirement |
|---|---|---|
| Z smooth rod nominal diameter | **12.0 mm** (end-cap pass-through hole `Ø13.00 mm`, LM12LUU cradle `Ø21.1–21.4 mm × 57.4 mm`) | `rod_d = 12 mm` (parametric; tested 8 / 10 / 12 mm) |
| Rod centerline to 2020 extrusion face | **12.00 mm** (`Z = 0` mount face → `Z = 12.00` rod axis in STL) | **CRITICAL:** `rod_offset = 12.0 mm` |
| Bed 2020 mounting bolt pitch | **32.00 mm** (`±16.00 mm` horizontally along 2020 T-slot) | **CRITICAL:** `mount_pitch = 32.0 mm` |
| Mounting bolt size | **M5** into 2020 T-nuts (original hole `Ø5.31 mm`) | `mount_hole_d = 5.4 mm` with `45°` printable teardrop roof |
| Mounting flange thickness | **5.00 mm** (`Z = 0..5.0` at M5 ears) | `flange_t = 5.0 mm` |
| Outer width across M5 ears | `42.00 mm` (`±21.0 mm`, `R5` ear tips) | `43.00 mm` (`±21.5 mm`, `ear_end_margin = 5.5 mm`, `2.8 mm` solid wall outside M5 hole) |
| Original total axial length | **63.00 mm** (`57 mm` LM12LUU + `2 × 3 mm` end lips) | Parameterized `carriage_L`; shortened to **`45.0 mm`** (see §3) |
| Original outer clamp radius | `R = 13.50 mm` (`OD = 27.0 mm`) | Our barrel half-width is `10.65 mm` (`OD ≈ 21.3 mm`) — **more compact**, guaranteed frame clearance |
| Rear 2020 mating face | Completely flat (no T-slot key, zero protrusions past `Y = -12 mm`) | Flat rear face at `Y = -rod_offset`; clears Z Endstop Adjust mounted on top of right 2020 extrusion |
| Original M3 clamp hardware | 4× M3 holes (`Ø3.30 mm` at `X = ±13.0`, `Y_rel = ±14.5`) | **Eliminated** — monolithic 1-piece sleeve slides down from top of Z rod |

---

## 2. Inspiration & Printed Bushing Architecture

Analyzed `Inspiration/jxy1_scs_compliant_bushing.scad`, `Inspiration/jxy1_scs_printed_bearing_v1.sc`, and `Inspiration/renders/sc_SCS8UU_*.png`:

- **Continuous-perimeter folded compliant teeth:**
  - `n_teeth = 12` (for 12 mm rod; `8–10` for 8/10 mm rods).
  - `tooth_w = 1.80 mm` — exact `4 × 0.45 mm` extrusion width (2 perimeter loops out + 2 back per tooth) so a slicer with `0.45 mm` wall width and `4` wall loops prints continuous folded perimeters with **zero gap-fill and zero retraction blobs on the sliding lands**.
  - `tooth_depth = 1.60 mm` — radial compliance + dust/lubricant relief flutes between sliding lands.
  - Print orientation: **bore vertical along `+Z`**, standing flat on `Z = 0` (zero stair-stepping on sliding faces, zero supports needed).
- **SolidCraft construction pattern (proven zero-warning, 0-DOF):**
  1. Single unified 2D `Housing_Profile` on `XY` (`Z = 0`) with outer contour + inner tooth-root circle (`2 * r_out`), extruded `+Z` by `carriage_L`.
  2. Single `Tooth_Profile` rectangle (`r_in - 0.5 mm` to `r_out + 0.8 mm`, `±tooth_w / 2`), extruded `join` by `carriage_L`, then `solid.pattern.circular` (`axis: "Z"`, `count: "n_teeth"`).
  3. `solid.cylinder` cut (`diameter: "bore_d"`) trims all 12 teeth to exact concentric cylindrical lands.
  4. `solid.cone` cuts for top lead-in chamfer (`Bore_Chamfer_Top`) and gentle bottom relief taper (`Bore_Bottom_Relief_Taper`).
  5. `Mount_Holes_Sketch` on `XZ` (`offset: "-rod_offset - 1 mm"`, note SolidCraft `XZ` has sketch `x = +X`, sketch `y = -Z`, normal `+Y`) with two 270°-arc + 45°-roof teardrop M5 holes, extruded `cut` by `flange_t + 2 mm`.

---

## 3. Complete Design Iteration History (v1 → v4)

### v1 — 63 mm Length, Floating Tapered Mounting Ears (Superseded)
- Built live in SolidCraft with `carriage_L = 63 mm`, `rod_d = 12 mm`, `radial_clr = 0.12 mm` (`bore_d = 12.24 mm`), `barrel_wall = 3.0 mm`, and side mounting ears tapering at `51.3°` starting at `Z ≈ 12.5 mm`.
- **User feedback:** Circled the lower ear junctions — floating angled ears starting mid-air off the side of the barrel are bad for 3D printing; requested a full pillar or fillet.

### v2 — Full-Height Vertical Pillar Flange (`Z = 0 .. carriage_L`), 63 mm → 45 mm (Superseded)
- Replaced floating ears with a **full-height monolithic vertical pillar flange** (`Z = 0 .. carriage_L`) unified into `Housing_Profile` (matching `Inspiration/renders/sc_SCS8UU_iso.png`):
  - **Zero exterior overhangs**, huge `43 mm` flat bed adhesion base, higher cantilever stiffness, reversible top-to-bottom symmetry.
  - `edge_chamfer = 1.0 mm` on outer flange edges; `inner_chamfer = 0.6 mm` at flange-to-barrel corner; `barrel_wall = 2.8 mm`.
- **Length engineering analysis (`63 mm` vs `45 mm`):**
  - Classic HyperCube uses a cantilevered bed (`a ≈ 100 mm`) + `T8×8` leadscrew (`8 mm/rev`).
  - PLA-on-steel sliding friction `μ ≈ 0.12–0.18` gives an IGUS 2:1 cantilever stick-slip threshold of `L_lock ≈ 2 · μ · a ≈ 30 mm`.
  - `≤ 35 mm` risks stick-slip binding/chatter; **`45 mm`** sits comfortably above `30 mm`, saves ~29% filament/print time (`17.7 cm³` vs `24.9 cm³`), recovers `+18 mm` Z travel, and reduces drag on snugger fits. (`63 mm` remains a one-parameter change if front-edge sag ever matters.)
- Batch-exported tolerance test sets (`12.10–12.35 mm` at 63 mm & 45 mm, plus 10 mm fit-test rings `12.10–12.45 mm`).

### v3 — Removed Bottom 45° Inward Overhang Chamfer, 12.48 mm (Superseded)
- **User feedback on `12.45 mm` full carriage:** Worked well overall, except the bottom `5–10 mm` near the build plate was sticky/tight; user circled the bottom 45° bore chamfer (`Bore_Chamfer_Bottom`).
- **Root cause:** Top chamfer widens *outward* going up (100% supported); bottom chamfer narrowed *inward over empty air* on layers 1–4 where cooling fan was off/ramping near the `60 °C` bed, causing all 12 tiny tooth tips to curl/bulge inward.
- Removed `Bore_Chamfer_Bottom` (leaving only `chamfer_top = 0.80 mm`), deleted 24 old generated STLs, rebuilt and exported `12.48 mm`.

### v4 (CURRENT PRODUCTION DESIGN) — `45 mm`, `12.50 mm` Bore + `88.2°` Gentle Bottom Relief Taper
- **User feedback on v3 (`12.48 mm`, no bottom chamfer):** Still sticky ONLY in the first few mm near the build plate, smooth everywhere above!
- **Root cause:** Non-overhang build-plate-zone compression: Z-offset / leadscrew squish or ABL bed-mesh fade (`M420 S1 Z10`) in the first `0–10 mm`, plus `60 °C` bed heat soak (right at PLA's `T_g ≈ 55–60 °C`) + solid bottom layers (`25%` infill-wall overlap pushing inner walls inward).
- **Engineering fix (`Bore_Bottom_Relief_Taper`):**
  - Added a parametric ultra-steep **`88.2°`** bottom relief cone (`relief_bot_h = 7.0 mm`, `relief_bot_r = 0.22 mm`):
    - Opens bore by `+0.44 mm` diameter at `Z = 0` (`12.940 mm`), tapering smoothly to exact **`12.500 mm`** at `Z = 7.0 mm`.
    - Only **`0.0063 mm` (6 microns) horizontal step per `0.20 mm` layer** (`98.5%` supported directly on solid plastic below — zero overhang curl).
    - Preserves **`37.2 mm`** of full-contact precision `12.500 mm` gliding bore (`Z = 7.0 .. 44.2 mm`) — well above `30 mm`, so **zero radial backlash**.
- **User calibration decision:** Based on real print shrinkage (`12.48 mm` CAD printed at `12.06 mm` actual = **`0.42 mm` diametral shrinkage**), tested `12.52` / `12.55` 10 mm rings (targeting `~12.10–12.14 mm` actual zero-drag sliding fit at `8 mm/s` Z), and requested **`12.50 mm` complete Z carriage** as final export.

---

## 4. Complete Current Parameter Tables & Verified Geometry

### A. Full Z-Carriage (`HyperCube_Z_Carriage_Printed_Bushing.sc` — v4)

| Parameter | Current Default | Unit | Notes |
|---|---|---|---|
| `rod_d` | `12 mm` | mm | Smooth rod nominal diameter (tested rebuilds at 8 / 10 / 12 mm) |
| `radial_clr` | `0.250 mm` | mm | Per-side radial offset (`bore_d = rod_d + 2 * radial_clr = 12.500 mm`) |
| `n_teeth` | `12` | (unitless) | Number of compliant sliding ribs |
| `tooth_w` | `1.80 mm` | mm | Exact `4 × 0.45 mm` nozzle line width |
| `tooth_depth` | `1.60 mm` | mm | Radial flute depth |
| `chamfer_top` | `0.80 mm` | mm | Supported `45°` top lead-in chamfer (`Z = 44.2..45.0`) |
| `relief_bot_h` | `7.0 mm` | mm | Height of gentle `88.2°` bottom relief taper (`Z = 0..7.0`) |
| `relief_bot_r` | `0.22 mm` | mm | Radial flare at `Z = 0` (`+0.44 mm` diameter; set `0` if unwanted) |
| `carriage_L` | `45 mm` | mm | Total axial height along Z rod (63 mm for original LM12LUU length) |
| `rod_offset` | `12 mm` | mm | Flat rear 2020 face (`Y = -12`) to rod centerline (`Y = 0`) |
| `barrel_wall` | `2.8 mm` | mm | Solid housing wall outside tooth-root circle `r_out` |
| `mount_pitch` | `32 mm` | mm | M5 horizontal bolt center spacing (`X = ±16.0 mm`) |
| `mount_hole_d` | `5.4 mm` | mm | M5 bolt clearance diameter (45° teardrop roof pointing `+Z`) |
| `flange_t` | `5.0 mm` | mm | Full-height vertical mounting flange thickness (`Y = -12..-7`) |
| `ear_end_margin` | `5.5 mm` | mm | Material past M5 bolt center to outer flange edge (`X = ±21.5`) |
| `edge_chamfer` | `1.0 mm` | mm | 45° outer vertical flange corner chamfers |
| `inner_chamfer` | `0.6 mm` | mm | 45° flange-to-barrel transition chamfer |

**Derived expressions (auto-recompute):**
- `bore_d = rod_d + 2 * radial_clr` → `12.500 mm`
- `r_in = bore_d / 2` → `6.250 mm`
- `r_out = r_in + tooth_depth` → `7.850 mm` (leaves `4.15 mm` rear wall to `Y = -12`)
- `barrel_half_w = r_out + barrel_wall` → `10.650 mm` (flat flange starts at `X = 11.250 mm`, leaving **`4.750 mm`** radial clearance to M5 center at `16.000 mm` > `4.25 mm` ISO 4762 M5 SHCS radius)
- `crown_chamfer = 0.52 * barrel_half_w` → `5.538 mm`
- `ear_half_w = mount_pitch / 2 + ear_end_margin` → `21.500 mm`

**Verified v4 STL measurements (`stl/HyperCube_Z_Carriage_12mm_L45_bore_12.50mm.stl`):**
- Single closed solid (`96` faces: `24` cones, `26` cylinders, `46` planes; `17,718 mm³`, `950,284` bytes, `19,004` tris)
- Bbox: `X[-21.500..21.500]` (`43.00 mm`), `Y[-12.000..10.650]` (`22.65 mm`), `Z[0.000..45.000]` (`45.00 mm`)
- Bore profile measured directly from STL mesh:
  - `Z = 0.0 mm`: **`12.940 mm`**
  - `Z = 7.0 → 44.2 mm` (`37.2 mm` precision bore): **`12.500 mm`**
  - `Z = 45.0 mm` (top lead-in chamfer): **`14.100 mm`**
- M5 teardrop holes: centered at `X = ±16.000 mm`, `Z = 22.500 mm`, `R = 2.700 mm`, `Y[-12.00..-7.00]`.

### B. 10 mm Fit-Test Ring (`HyperCube_Z_Bushing_Fit_Test_Ring.sc` — v2)

| Parameter | Current Default | Notes |
|---|---|---|
| `rod_d` | `12 mm` | Nominal rod diameter |
| `radial_clr` | `0.260 mm` | `bore_d = 12.52 mm` (`0.275 mm` → `12.55 mm`) |
| `n_teeth` / `tooth_w` / `tooth_depth` | `12` / `1.80 mm` / `1.60 mm` | Identical to full Z carriage |
| `chamfer_top` | `0.80 mm` | Supported top chamfer only (**no bottom 45° overhang**) |
| `ring_H` | `10 mm` | ~3.5 g PLA, ~10 min print |
| `rod_offset` / `barrel_wall` | `12 mm` / `2.8 mm` | Identical outer barrel wall stiffness to full Z carriage |
| `label_depth` | `0.6 mm` | Auto-engraved `number(bore_d, 2)` on flat back (`Y = -12 mm`), built-in font (no `bold: true` — built-in font has no bold face) |

---

## 5. Slicer & Print Forensics Knowledge Base (Proven from Actual G-Code)

### A. Artifacts in First Print (`Printed/HyperCube_Z_Carriage_12mm_bore_12.20mm_PLA_2h5m.gcode`, photos `9.53.21–24`)
- **Symptoms:** Hollow slots at the base of every tooth on the top face, horizontal ladder-like strings bridging across every tooth flute, and ooze blobs on inner tooth walls.
- **Forensic G-code findings:**
  1. `xy_hole_compensation = 0.15 mm` shrank every `1.80 mm` tooth to `1.50 mm` (and enlarged the `12.20 mm` bore to `12.50 mm`). With `wall_generator = classic`, `outer_wall_line_width = 0.42 mm`, `inner_wall_line_width = 0.44 mm`, 2 outer walls (`0.84 mm`) left a `0.66 mm` void too narrow for 2 inner walls (`0.88 mm`) → **hollow tooth roots + 22 `Gap infill` micro-segments/layer**.
  2. `retraction_minimum_travel = 3.8 mm` + `reduce_crossing_wall = 0` → **21 unretracted travel hops/layer**, including repeated **`3.45 mm` straight-line jumps across open tooth valleys** (`3.45 < 3.8`), dragging molten `210 °C` PLA across the flutes.
  3. Sliced with `Cbot CN-1 0.4 nozzle` Bowden profile (`retraction_length = 4 mm`, `enable_pressure_advance = 0`, `slow_down_for_layer_cooling = 0`), NOT `HyperCube 0.4 nozzle` Direct Drive (`0.9 mm` retract).

### B. `12.35` Fit vs `12.36` / `12.38` Not Fitting (`gcode/Fit_Test_Ring_30_35_PLA_40m12s.gcode` vs `Fit_Test_Ring_36_38mm_PLA_39m56s.gcode`)
- **Forensic G-code diff:** **Zero slicer config differences** (`@Cbot CN-1 0.4 nozzle V16 - Bearing`: `0.45 mm` all walls, `4` loops, `xy_hole_compensation = 0`, `reduce_crossing_wall = 1`, `205 °C / 60 °C`, `100%` fan, `flow = 0.978`, `slow_down_for_layer_cooling = 0`, `enable_arc_fitting = enabled`).
- **Actual extruded bore diameters across all 50 layers:** `12.30 → 12.290`, `12.35 → 12.341`, `12.36 → 12.351`, `12.38 → 12.371 mm`; `0` unretracted bore crossings; `0` seams on tooth faces (all seams in root valleys `R ≈ 8.02 mm`).
- **Conclusion:** CAD, STLs, and G-code were 100% ruled out. The `0.005–0.015 mm/side` CAD step is smaller than normal FDM run-to-run variance (`±0.03–0.08 mm` from spool diameter `±0.02 mm`, Z-offset/thermal drift between 11:07 PM and 12:35 AM runs, Bowden `4 mm` retract without PA, and `slow_down_for_layer_cooling = 0`). Also noted OrcaSlicer `enable_arc_fitting` produced mixed-radius `G2/G3` arcs (`R = 5.3–9.6 mm`) on the short tooth lands.

### C. Empirical Shrinkage & Target Fit on User's Printer (Cbot CN-1, PLA)
- **Measured shrinkage:** `12.48 mm` CAD printed at **`12.06 mm` actual** (**`-0.42 mm` diametral shrinkage**).
- **Target printed bore:** **`~12.10–12.14 mm` actual** (`0.05–0.07 mm` radial clearance) — slightly loose, zero-drag sliding fit so gravity preloads the cantilevered bed cleanly without stick-slip or `T8×8` Z-stall at `8 mm/s`.
- **Chosen CAD size:** **`12.50 mm`** (`radial_clr = 0.250 mm`) for the complete `45 mm` carriage (with `12.52` and `12.55` 10 mm fit-test rings also generated).

### D. Recommended OrcaSlicer Settings for Clean, Repeatable Bore Prints
- **Orientation:** Bore vertical on `Z = 0` — **no supports**.
- **`X-Y hole compensation`:** `0 mm` (never leave at `0.15 mm`!).
- **Walls:** `Classic` + `0.45 mm` outer/inner/default line width + `4` wall loops (fills `1.80 mm` teeth solidly with 0 tooth gap-fill) — OR `Arachne` with `4` loops.
- **Wall order:** `Outer wall / Inner wall` (reduces inward bore push from inner walls & bottom solid layers).
- **Seam:** `Aligned` on flat flange back (never on a tooth crest).
- **Travels:** `Avoid crossing wall = ON` (`reduce_crossing_wall = 1`), `Minimum travel after retraction = 1.0 mm` (not `3.8 mm`).
- **Arc fitting:** `OFF` (cleaner linear segments on short tooth lands).
- **Thermal / bottom zone:** Bed temp `50–55 °C` (or `60 °C` layer 1 → `50 °C` rest, below PLA `T_g`), `Bottom shell layers = 2–3`, `Elephant foot compensation = 0.15–0.20 mm`, `Slow down for better layer cooling = ON`, `30–40%` Gyroid infill.
- **Assembly break-in:** Wipe `12 mm` rods lightly with PTFE/silicone lube (e.g., Super Lube) and stroke 20–30 times to lap tooth crests.

---

## 6. Toolchain & CLI Regeneration Recipes

- **SolidCraft CLI executable:** `D:\Program Files\SolidCraft\solidcraft-cli.exe`
- **Desktop app:** `D:\Program Files\SolidCraft\solidcraft.exe` (MCP `solidcraft-live` connects on `127.0.0.1:27878` when open).
- **CRITICAL MULTI-PROJECT SAFETY RULE:** The user actively works on a separate **`JXY2-300`** printer assembly in SolidCraft (`JXY2-300_skeleton.sc`, `JXY2-300_frame.sc`, `JXY2-300_zax.sc`). When using live MCP tools, **ALWAYS** use `file.new {new_tab: true}` or target explicit `document_id` and guard body names — or run headless via `solidcraft-cli` so other open tabs are never touched!
- **One-line CLI export for any bore diameter or length (no desktop app required):**
  ```powershell
  # Example: export 45 mm carriage at 12.52 mm bore (radial_clr = (12.52 - 12.00)/2 = 0.260)
  solidcraft-cli run --in HyperCube_Z_Carriage_Printed_Bushing.sc --param "carriage_L=45" --param "radial_clr=0.260" --out stl\HyperCube_Z_Carriage_12mm_L45_bore_12.52mm.stl

  # Example: export 63 mm carriage at 12.50 mm bore with zero bottom relief
  solidcraft-cli run --in HyperCube_Z_Carriage_Printed_Bushing.sc --param "carriage_L=63" --param "radial_clr=0.250" --param "relief_bot_r=0" --out stl\HyperCube_Z_Carriage_12mm_L63_bore_12.50mm.stl

  # Example: export 10 mm fit-test ring at 12.50 mm bore (auto-engraves "12.50")
  solidcraft-cli run --in HyperCube_Z_Bushing_Fit_Test_Ring.sc --param "radial_clr=0.250" --out stl\fit_test\Fit_Test_Ring_10mm_bore_12.50mm.stl
  ```

---

## 7. Complete File Inventory (Files Created/Managed by `Caliper` Pre-Restructure)

| Pre-Restructure Path | Version / Status | Description |
|---|---|---|
| `HyperCube_Z_Carriage_Printed_Bushing.sc` | **v4 (current)** | Parametric SolidCraft CAD (`L=45`, `bore=12.50`, `88.2°` bottom relief `7×0.22`, `0.80` top chamfer) |
| `HyperCube_Z_Carriage_Printed_Bushing.step` | **v4 (current)** | STEP export matching v4 `.sc` (`12.50 mm`, `L=45`) |
| `HyperCube_Z_Carriage_Printed_Bushing_iso.png` | v2 render | Isometric preview of the 45 mm full-height pillar flange silhouette |
| `stl/HyperCube_Z_Carriage_12mm_L45_bore_12.50mm.stl` | **v4 (current)** | Latest complete Z-carriage STL (`D_bot=12.940`, `D_mid=12.500`, `D_top=14.100`, `950 KB`) |
| `stl/HyperCube_Z_Carriage_12mm_L45_bore_12.48mm.stl` | v4 (`12.48`) | Previous v4 complete Z-carriage STL (`D_bot=12.920`, `D_mid=12.480`, `D_top=14.080`, `884 KB`) |
| `HyperCube_Z_Bushing_Fit_Test_Ring.sc` | **v2 (current)** | Parametric 10 mm fit-test ring CAD (no bottom chamfer, auto-engraved bore label) |
| `stl/fit_test/Fit_Test_Ring_10mm_bore_12.52mm.stl` | **v2 (current)** | 10 mm fit-test ring (`D=12.520`, engraved `12.52`, no bottom chamfer) |
| `stl/fit_test/Fit_Test_Ring_10mm_bore_12.55mm.stl` | **v2 (current)** | 10 mm fit-test ring (`D=12.550`, engraved `12.55`, no bottom chamfer) |
| `stl/fit_test/Fit_Test_Ring_preview.png` | preview | Render showing rear engraved label + 12-tooth bore |
| `*.sc.bak` | SolidCraft auto-backup | Safe to delete or ignore during repo restructure |

*(All original/user directories — `Original/`, `Inspiration/`, `Documentation/`, `CAD/`, `CAD_Assembly/`, `3mf/`, `Printed/`, `gcode/`, `Images/`, `Reference/`, and `Vektor_Context.md` — were left completely intact.)*

---

## 8. Embedded Exact SolidCraft Rebuild Scripts (Zero-Loss Recovery)

If the `.sc` files ever need to be recreated cleanly from scratch via `solidcraft-cli run <file>.json --save <out>.sc`:

### 8.1 Full Z-Carriage v4 (`build_z_carriage_v4.json`)
```json
{
  "commands": [
    {"command": "parameters.add", "params": {"name": "rod_d", "expression": "12 mm"}},
    {"command": "parameters.add", "params": {"name": "radial_clr", "expression": "0.250 mm"}},
    {"command": "parameters.add", "params": {"name": "n_teeth", "expression": "12", "unit": ""}},
    {"command": "parameters.add", "params": {"name": "tooth_w", "expression": "1.80 mm"}},
    {"command": "parameters.add", "params": {"name": "tooth_depth", "expression": "1.60 mm"}},
    {"command": "parameters.add", "params": {"name": "chamfer_top", "expression": "0.80 mm"}},
    {"command": "parameters.add", "params": {"name": "relief_bot_h", "expression": "7.0 mm"}},
    {"command": "parameters.add", "params": {"name": "relief_bot_r", "expression": "0.22 mm"}},
    {"command": "parameters.add", "params": {"name": "carriage_L", "expression": "45 mm"}},
    {"command": "parameters.add", "params": {"name": "rod_offset", "expression": "12 mm"}},
    {"command": "parameters.add", "params": {"name": "barrel_wall", "expression": "2.8 mm"}},
    {"command": "parameters.add", "params": {"name": "mount_pitch", "expression": "32 mm"}},
    {"command": "parameters.add", "params": {"name": "mount_hole_d", "expression": "5.4 mm"}},
    {"command": "parameters.add", "params": {"name": "flange_t", "expression": "5.0 mm"}},
    {"command": "parameters.add", "params": {"name": "ear_end_margin", "expression": "5.5 mm"}},
    {"command": "parameters.add", "params": {"name": "edge_chamfer", "expression": "1.0 mm"}},
    {"command": "parameters.add", "params": {"name": "inner_chamfer", "expression": "0.6 mm"}},
    {"command": "parameters.add", "params": {"name": "bore_d", "expression": "rod_d + 2 * radial_clr"}},
    {"command": "parameters.add", "params": {"name": "r_in", "expression": "bore_d / 2"}},
    {"command": "parameters.add", "params": {"name": "r_out", "expression": "r_in + tooth_depth"}},
    {"command": "parameters.add", "params": {"name": "barrel_half_w", "expression": "r_out + barrel_wall"}},
    {"command": "parameters.add", "params": {"name": "crown_chamfer", "expression": "0.52 * barrel_half_w"}},
    {"command": "parameters.add", "params": {"name": "ear_half_w", "expression": "mount_pitch / 2 + ear_end_margin"}},
    {"command": "sketch.create", "params": {"plane": "XY", "name": "Housing_Profile"}},
    {"command": "sketch.line", "params": {
      "points": [
        ["ear_half_w - edge_chamfer",        "-rod_offset"],
        ["ear_half_w",                       "-rod_offset + edge_chamfer"],
        ["ear_half_w",                       "-rod_offset + flange_t - edge_chamfer"],
        ["ear_half_w - edge_chamfer",        "-rod_offset + flange_t"],
        ["barrel_half_w + inner_chamfer",    "-rod_offset + flange_t"],
        ["barrel_half_w",                    "-rod_offset + flange_t + inner_chamfer"],
        ["barrel_half_w",                    "barrel_half_w - crown_chamfer"],
        ["barrel_half_w - crown_chamfer",    "barrel_half_w"],
        ["-(barrel_half_w - crown_chamfer)", "barrel_half_w"],
        ["-barrel_half_w",                   "barrel_half_w - crown_chamfer"],
        ["-barrel_half_w",                   "-rod_offset + flange_t + inner_chamfer"],
        ["-(barrel_half_w + inner_chamfer)", "-rod_offset + flange_t"],
        ["-(ear_half_w - edge_chamfer)",     "-rod_offset + flange_t"],
        ["-ear_half_w",                      "-rod_offset + flange_t - edge_chamfer"],
        ["-ear_half_w",                      "-rod_offset + edge_chamfer"],
        ["-(ear_half_w - edge_chamfer)",     "-rod_offset"]
      ],
      "closed": true
    }},
    {"command": "sketch.circle.center", "params": {"center": [0, 0], "radius": 7.85}},
    {"command": "sketch.constraint.coincident", "params": {"a": "origin", "b": "c1.center"}},
    {"command": "sketch.dimension", "params": {"entities": ["c1"], "type": "diameter", "value": "2 * r_out"}},
    {"command": "sketch.finish", "params": {}},
    {"command": "solid.extrude", "params": {"sketch": "Housing_Profile", "distance": "carriage_L", "body_name": "Z_Carriage_Printed_Bushing", "name": "Housing_Body"}},
    {"command": "sketch.create", "params": {"plane": "XY", "name": "Tooth_Profile"}},
    {"command": "sketch.line", "params": {
      "points": [
        ["r_in - 0.5 mm",  "-tooth_w / 2"],
        ["r_out + 0.8 mm", "-tooth_w / 2"],
        ["r_out + 0.8 mm", "tooth_w / 2"],
        ["r_in - 0.5 mm",  "tooth_w / 2"]
      ],
      "closed": true
    }},
    {"command": "sketch.finish", "params": {}},
    {"command": "solid.extrude", "params": {"sketch": "Tooth_Profile", "distance": "carriage_L", "operation": "join", "name": "Tooth_Single"}},
    {"command": "solid.pattern.circular", "params": {"features": ["Tooth_Single"], "axis": "Z", "count": "n_teeth", "name": "Compliant_Teeth_Pattern"}},
    {"command": "solid.cylinder", "params": {"diameter": "bore_d", "height": "carriage_L + 2 mm", "base": [0, 0, -1], "axis": "Z", "operation": "cut", "name": "Bore_Inner_Cut"}},
    {"command": "solid.cone", "params": {"base": [0, 0, -0.5], "axis": "Z", "height": "relief_bot_h + 0.5 mm", "radius": "r_in + relief_bot_r * (relief_bot_h + 0.5 mm) / relief_bot_h", "top_radius": "r_in", "operation": "cut", "name": "Bore_Bottom_Relief_Taper"}},
    {"command": "solid.cone", "params": {"base": [0, 0, "carriage_L - chamfer_top"], "axis": "Z", "height": "chamfer_top + 0.5 mm", "radius": "r_in", "top_radius": "r_in + chamfer_top + 0.5 mm", "operation": "cut", "name": "Bore_Chamfer_Top"}},
    {"command": "sketch.create", "params": {"plane": "XZ", "offset": "-rod_offset - 1 mm", "name": "Mount_Holes_Sketch"}},
    {"command": "sketch.line", "params": {
      "points": [
        ["mount_pitch / 2 - (mount_hole_d / 2) * 0.70710678", "-carriage_L / 2 - (mount_hole_d / 2) * 0.70710678"],
        ["mount_pitch / 2",                                   "-carriage_L / 2 - (mount_hole_d / 2) * 1.41421356"],
        ["mount_pitch / 2 + (mount_hole_d / 2) * 0.70710678", "-carriage_L / 2 - (mount_hole_d / 2) * 0.70710678"]
      ],
      "closed": false
    }},
    {"command": "sketch.arc.three_point", "params": {
      "start": "p3",
      "through": ["mount_pitch / 2", "-carriage_L / 2 + (mount_hole_d / 2)"],
      "end": "p1"
    }},
    {"command": "sketch.line", "params": {
      "points": [
        ["-(mount_pitch / 2) - (mount_hole_d / 2) * 0.70710678", "-carriage_L / 2 - (mount_hole_d / 2) * 0.70710678"],
        ["-(mount_pitch / 2)",                                   "-carriage_L / 2 - (mount_hole_d / 2) * 1.41421356"],
        ["-(mount_pitch / 2) + (mount_hole_d / 2) * 0.70710678", "-carriage_L / 2 - (mount_hole_d / 2) * 0.70710678"]
      ],
      "closed": false
    }},
    {"command": "sketch.arc.three_point", "params": {
      "start": "p7",
      "through": ["-(mount_pitch / 2)", "-carriage_L / 2 + (mount_hole_d / 2)"],
      "end": "p5"
    }},
    {"command": "sketch.finish", "params": {}},
    {"command": "solid.extrude", "params": {"sketch": "Mount_Holes_Sketch", "distance": "flange_t + 2 mm", "operation": "cut", "name": "Mount_Holes_Cut"}},
    {"command": "appearance.assign", "params": {"bodies": ["Z_Carriage_Printed_Bushing"], "color": "#3b5998", "opacity": 1, "pbr": {"metallic": 0.0, "roughness": 0.42, "dielectric_ior": 1.5}}},
    {"command": "body.print_face", "params": {"body": "Z_Carriage_Printed_Bushing", "point": [0, -10, 0]}}
  ]
}
```

### 8.2 10 mm Fit-Test Ring v2 (`build_ring_v2.json`)
```json
{
  "commands": [
    {"command": "parameters.add", "params": {"name": "rod_d", "expression": "12 mm"}},
    {"command": "parameters.add", "params": {"name": "radial_clr", "expression": "0.260 mm"}},
    {"command": "parameters.add", "params": {"name": "n_teeth", "expression": "12", "unit": ""}},
    {"command": "parameters.add", "params": {"name": "tooth_w", "expression": "1.80 mm"}},
    {"command": "parameters.add", "params": {"name": "tooth_depth", "expression": "1.60 mm"}},
    {"command": "parameters.add", "params": {"name": "chamfer_top", "expression": "0.80 mm"}},
    {"command": "parameters.add", "params": {"name": "ring_H", "expression": "10 mm"}},
    {"command": "parameters.add", "params": {"name": "rod_offset", "expression": "12 mm"}},
    {"command": "parameters.add", "params": {"name": "barrel_wall", "expression": "2.8 mm"}},
    {"command": "parameters.add", "params": {"name": "label_depth", "expression": "0.6 mm"}},
    {"command": "parameters.add", "params": {"name": "bore_d", "expression": "rod_d + 2 * radial_clr"}},
    {"command": "parameters.add", "params": {"name": "r_in", "expression": "bore_d / 2"}},
    {"command": "parameters.add", "params": {"name": "r_out", "expression": "r_in + tooth_depth"}},
    {"command": "parameters.add", "params": {"name": "barrel_half_w", "expression": "r_out + barrel_wall"}},
    {"command": "parameters.add", "params": {"name": "crown_chamfer", "expression": "0.52 * barrel_half_w"}},
    {"command": "sketch.create", "params": {"plane": "XY", "name": "Ring_Profile"}},
    {"command": "sketch.line", "params": {
      "points": [
        ["-barrel_half_w",                   "-rod_offset"],
        ["barrel_half_w",                    "-rod_offset"],
        ["barrel_half_w",                    "barrel_half_w - crown_chamfer"],
        ["barrel_half_w - crown_chamfer",    "barrel_half_w"],
        ["-(barrel_half_w - crown_chamfer)", "barrel_half_w"],
        ["-barrel_half_w",                   "barrel_half_w - crown_chamfer"]
      ],
      "closed": true
    }},
    {"command": "sketch.circle.center", "params": {"center": [0, 0], "radius": 7.86}},
    {"command": "sketch.constraint.coincident", "params": {"a": "origin", "b": "c1.center"}},
    {"command": "sketch.dimension", "params": {"entities": ["c1"], "type": "diameter", "value": "2 * r_out"}},
    {"command": "sketch.finish", "params": {}},
    {"command": "solid.extrude", "params": {"sketch": "Ring_Profile", "distance": "ring_H", "body_name": "Z_Bushing_Fit_Test_Ring", "name": "Ring_Body"}},
    {"command": "sketch.create", "params": {"plane": "XY", "name": "Tooth_Profile"}},
    {"command": "sketch.line", "params": {
      "points": [
        ["r_in - 0.5 mm",  "-tooth_w / 2"],
        ["r_out + 0.8 mm", "-tooth_w / 2"],
        ["r_out + 0.8 mm", "tooth_w / 2"],
        ["r_in - 0.5 mm",  "tooth_w / 2"]
      ],
      "closed": true
    }},
    {"command": "sketch.finish", "params": {}},
    {"command": "solid.extrude", "params": {"sketch": "Tooth_Profile", "distance": "ring_H", "operation": "join", "name": "Tooth_Single"}},
    {"command": "solid.pattern.circular", "params": {"features": ["Tooth_Single"], "axis": "Z", "count": "n_teeth", "name": "Compliant_Teeth_Pattern"}},
    {"command": "solid.cylinder", "params": {"diameter": "bore_d", "height": "ring_H + 2 mm", "base": [0, 0, -1], "axis": "Z", "operation": "cut", "name": "Bore_Inner_Cut"}},
    {"command": "solid.cone", "params": {"base": [0, 0, "ring_H - chamfer_top"], "axis": "Z", "height": "chamfer_top + 0.5 mm", "radius": "r_in", "top_radius": "r_in + chamfer_top + 0.5 mm", "operation": "cut", "name": "Bore_Chamfer_Top"}},
    {"command": "sketch.create", "params": {
      "plane": {"origin": [0, 0, 0], "x_dir": [1, 0, 0], "y_dir": [0, 0, 1]},
      "offset": "rod_offset",
      "name": "Label_Sketch"
    }},
    {"command": "sketch.text", "params": {
      "text_expression": "number(bore_d, 2)",
      "at": [0, "ring_H / 2"],
      "height": "4.6 mm",
      "align": "center",
      "vertical_align": "middle"
    }},
    {"command": "sketch.finish", "params": {}},
    {"command": "solid.extrude", "params": {"sketch": "Label_Sketch", "distance": "label_depth", "direction": "negative", "operation": "cut", "name": "Label_Engrave"}},
    {"command": "appearance.assign", "params": {"bodies": ["Z_Bushing_Fit_Test_Ring"], "color": "#3b5998", "opacity": 1, "pbr": {"metallic": 0.0, "roughness": 0.42, "dielectric_ior": 1.5}}},
    {"command": "body.print_face", "params": {"body": "Z_Bushing_Fit_Test_Ring", "point": [0, -10, 0]}}
  ]
}
```
