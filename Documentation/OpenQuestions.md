# Open Questions & Remaining Measurements

> **Updated with uploaded STLs & Mean Well SE-450 datasheet:**
> - **Resolved:** `3-way-2020.stl`, `2020_Extruder_Motor_Mount.stl` + **Creality MK8 Metal Extruder**, `RAMPS_mount.stl`, `RepRapDiscount_Smart_Controller_mount.stl` (×2), `EndStopNano_8mm.stl`, **Mean Well SE-450-12 PSU**, **bed-frame corner bracket** (reference only), **`LM8LUU` (`8×15×45 mm`) Y bearings**, **`8 mm` X & Y smooth rods**, and **`T8` leadscrew (`2 mm` pitch × `4` starts = `8 mm/rev` lead)**.
> - All 6 uploaded STLs are archived in `Documentation/cad/sources/` (**zero missing printed-part STLs remain!**).

## Remaining Measurements (Most Important First, 6 items)

| # | Measurement | Why It Matters | Current `EST` Value |
| --- | --- | --- | --- |
| 1 | Outer 2020 **frame W × D × H** (mm, rail faces excluding 5 mm corner-bracket wrap) | Drives all 12 frame rails, rods, belts, and clearances | `340 × 343 × 350 mm` |
| 2 | **Z smooth rod** OD & cut length (mm) | Sets Z carriage fit & top protrusion above rail | `12 × 400 mm` |
| 3 | **Bed 2020 rails**: side-arm & cross-rail lengths + plate W × D (mm) | Fixes bed carriage width, Z-rod X-spacing, and travel | `265 / 135 mm`; bed `200×200` |
| 4 | **X & Y smooth rod** cut lengths (mm) + how 8 mm X rods adapt to `XY_Joiner` `10.30 mm` bore & `X_Carriage` | Both confirmed **8 mm OD**; checks sleeves/bushings & travel | X `8×300`, Y `8×303 mm` |
| 5 | **Leadscrew** cut length (mm) | Pitch resolved (**T8, 2 mm pitch × 4 starts = 8 mm/rev**) | `300 mm` (`EST`) |
| 6 | Rear frame inner face → **bed side/cross rail rear faces** (mm) + **belt gap** (`XY-003` vs `XY-004`) + **XY-L cap** height | Confirms `35.75`/`38.50 mm` setback, `14`/`13 mm` belt delta & motor clearance | `EST`/`STL` |

## Remodelling Checklist (STL/APPROX → Editable Parametric Solids)

- **Already parametric B-Rep solids with real holes in `build_as_built_cad.py`:** 2020 butt-joint frame, bed carriage, rods/leadscrew/coupler/nut, `3-way-2020` corner brackets (55×55×55 mm w/ 20 mm channels & M5 holes), Mean Well `SE-450-12` PSU (225×124×50 mm w/ 8× M4 holes), `XY-001/002`, `Z-001`, `Z-004`, `Z-005`, `Z-006`, green/black belts.
- **High-priority remodelling if editing fine ribs/clips:** `XY_Joiner_v1.1`, `XY_Clamp_v1.1`, `XY_Idler`, `X_Carriage_v1.2`, `E3D_mount_v1.1`, `E3D_clamp`, `Y_Shaft_Clamp` (×2), plus the 5 newly supplied STLs (`3-way-2020`, `2020_Extruder_Motor_Mount`, `RAMPS_mount`, `RepRapDiscount_Smart_Controller_mount`, `EndStopNano_8mm`) currently modeled as clean envelope solids.
- **Still `APPROX` (no STL):** white bed-frame corner brackets (`FRM-BRK-BED-*`), Creality **MK8 Metal Extruder**, LCD2004 PCB, E3D V6/fans, XY-L rear cap, PTFE/wiring.
