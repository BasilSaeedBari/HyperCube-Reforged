# Reference Analysis: Printrbot Play (Model 1505) SolidCraft Assembly

Read-only structural analysis of [`references/printrbot_play/play-complete.sc`](../references/printrbot_play/play-complete.sc) (`16.1 MB`, `solidcraft/102`, `solidcraft-container/1`, `1,298` cached bodies, `385` features). Raw JSON dump: [`data/play_reference_analysis.json`](data/play_reference_analysis.json).

---

## Key Methods They Used

### 1. Subassembly Hierarchy (128 components, 326 occurrences)
Top-level root `PB_Play_v1.00` groups functional subassemblies mirroring physical build order:
- `PB Play Full Base v1.00` (frame base, Z rod, clamp, `LM8UU`, motors, pulleys, Y endstop)
- `PB Play Side-R` / `Side-L` / `PB Play Top`
- `PB Mini Bed` (Y rods, bed plate, bar ends, belt tensioner)
- `BP Play X-Z Bridge` (connection plate, X rods, Z nut, clamps, pulleys, X motor, X endstop)
- `PB Play X-Cart` (extruder, carriage, Z sensor, shroud)
- `PB Play Spool Holder`

### 2. Selective STEP Import + Cleanup Features
- Imported one vendor master STEP (`PB_Play_v1.00.stp`, `6.56 MB`, 292 bodies) with a **`skip` list of 251** placeholder/duplicate bodies, replacing bad geometry with clean native/linked parts.
- Cleaned leftover vendor artifacts using **named `remove` features** (e.g., `"Remove the maker's leftover construction surface"`, `"Remove the gear fused to the filament, and the plain ring standing for the idler bearing"`).
- Used **`body_transfer` (×10)** to move imported vendor bodies (motors, switches) into the right kinematic subassembly.
- Articulated vendor switches & added missing details in place (`sketch` ×56, `revolve` ×29, `extrude` ×27, `split` ×2, `box` ×4, `cylinder` ×6, `move` ×8).

### 3. External Linked "Vitamins" Library (33 links)
Reusable COTS parts live in separate `.sc` files referenced with `configuration` rows so one model covers multiple sizes:
- **`vitamins/`:** `Shaft coupler.sc` (2 configs), `Axial fan.sc`, `printrboard.sc`, `Leadscrew.sc`, `Push-in rubber foot.sc`, `Zip tie.sc`, `KK plug 2/3/4 pin.sc`, `Dupont housing.sc`, `In-line connector.sc`, `6-pin power plug.sc`, `Panel power jack.sc`, `Soldered wire end.sc`.
- **`new-parts/`:** `pulley-gt2-20t-printrbot.sc`, `bearing-624.sc`.
- **Global `params`:** `0` — dimensions live inside each part/vitamin file rather than the top-level assembly.

### 4. Native Fasteners Named by Function (26 part specs, 54 `thread` features)
Used SolidCraft's built-in parametric fastener families (`socket_head_cap_screw`, `button_head_cap_screw`, `pan_head_screw`, `set_screw`, `hex_nut_thin`, `washer_large_gost`, `washer`), named **by joint + size** instead of raw part numbers:
- Examples: `Panel screw M3 x 6`, `Z motor screw M3 x 6`, `Y motor screw M3 x 16`, `Bearing block screw M3 x 22`, `Board screw M3 x 6`.

### 5. Real Kinematic Joints (308) + Motion Couplings (9)
- **Joint breakdown:** `293 rigid`, `10 revolute`, `5 slider` — named `<kind>: <part B> to <part A> [<parent>/<occ>]`.
- **Couplings (`assembly.links`):**
  - `screw` coupling (`pitch = 1.5875 mm` = 1/16" ACME) linking Z leadscrew rotation → Z-bridge slider.
  - `rack_pinion` couplings (`radius = 6.3662 mm` = 20T GT2 pitch radius `20 × 2 / (2π)`) linking motor pulleys → carriage sliders.
- **Viewport hygiene:** All `312` joint glyphs hidden (`hidden_joints: 312`).

### 6. Routed Cable Bundles & Sleeves (70 `cable_routes`)
Every wire harness, braided sleeve (`od = 10 mm`), grommet lip (`od = 3 mm`), and heat-shrink joint (`od = 4.6 mm`) is a parametric **`cable_route`** generating a solid **`cable_body`**, with all 70 route curves hidden (`hidden_routes: 70`).

### 7. Explicit Assumption Naming + Variant Configurations
- Assumed geometry is labeled right in the feature name: `"Filament to melt zone, assumed"`, `"Filament bore, assumed 2 mm"`, `"Sleeve under clinch flange, assumed compression"`, `"X tensioner clearance 3.2 mm, ours"`.
- **`configs`** table swaps **appearances** (color variants like `White`) and **`suppress` flags** (swapping alternative shaft couplers).
- **Per-face PBR appearances** (`appearances.faces`) highlight details like the hotend nozzle tip without splitting bodies.

---

## How to Apply This to Your HyperCube SolidCraft Assembly

| Pattern from `play-complete.sc` | HyperCube Equivalent |
| --- | --- |
| Subassembly tree matching build order | `Frame_2020`, `Z_Axis_Bed`, `XY_Gantry`, `X_Carriage_Hotend`, `Electronics_PSU_LCD`, `Extruder_Bowden` |
| `vitamins/` linked `.sc` library | Move existing `cad/hardware/sources/` models (`GT2.sc`, `Acople Flexible.sc`, `RAMPs14.sc`, `nema17_motor_40mm.step`, `4020fan.STEP`) + add `LM8LUU.sc`, `LM12LUU.sc`, `F623ZZ.sc`, `T8x8_Leadscrew.sc`, `SE-450-12.sc`, `MK8_Extruder.sc`, `Zip_tie.sc` |
| `configs` variant suppression | **One assembly, two configs:** `As_Built` (`Z_Carriage_v1.1` + `2× Z_Carriage_clamp` + `LM12LUU`) vs. `Redesigned_Z_Bushing` (`Z-003` printed compliant bushing suppressed/unsuppressed!) |
| Motion couplings (`screw` + `rack_pinion`) | `screw` coupling (`lead = 8.0 mm/rev` = T8×8, 2 mm pitch × 4 starts) + two `rack_pinion` CoreXY couplings (`radius = 6.3662 mm` = 20T GT2!) |
| Functional fastener names | e.g., `Z carriage M5 x 10`, `XY motor M3 x 10`, `XY idler axle M3 x 35`, `E3D clamp M3 x 25` |
| `cable_routes` with hidden splines | Route PTFE Bowden tube, hotend red/yellow harness, Z/XY motor cables, LCD ribbon cables, PSU DC lines as `cable_body` features |
| Honest `"assumed"` feature names | Keep our `EST` / `APPROX` labels right on feature/component names until measured |
| Parametric master frame | Unlike `play-complete.sc` (`params: []`), keep top-level `frame_w`, `frame_d`, `frame_h`, `bed_side_l`, `bed_cross_l` in `build_as_built_cad.py` (or a master SolidCraft sketch) since HyperCube frames vary |
