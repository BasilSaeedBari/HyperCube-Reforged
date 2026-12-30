# Verification Report

> [!NOTE]
> **Historical baseline (2026-12-29):** Checks below ran against the initial `Original/` STL + `build123d` snapshot. For current SolidCraft assembly verification (`As_Built` 614 bodies / `Redesigned_Z_Bushing` 608 bodies, resolved `380 × 343 × 350` frame & `8 mm` X rods), see [`cad/assembly/README_APPROX_AND_OPEN.md`](../cad/assembly/README_APPROX_AND_OPEN.md).

Automated checks were executed by `scripts/build_assembly_and_verify.py` against `docs/data/stl_measurements.json`, `docs/data/cad_measurements.json`, and `docs/assembly.yaml`.

## Summary of Checks

| Check | Result | Details |
| --- | --- | --- |
| STL units verification | **PASS** | All 28 STLs verified in **mm** against known standards: NEMA 17 pitch `31.00 mm`, pilot `22.20 mm`, 2020 extrusion faces `20.00 mm`, E3D V6 groove `16.20 / 12.20 mm`, T8 nut flange `22.00 mm` / `16.00 mm` BCD. |
| Watertightness (`original/tech2c/stl/` + `Z-003`) | **WARN (1 fail)** | 27/28 STLs watertight. **FAIL:** `original/tech2c/stl/Bowden_Motor_v1.1.stl` (`watertight = False`). |
| `Z-001` → `Z-003` drop-in interface | **PASS** | `rod_offset`: `12.00` vs `12.00 mm` (Δ = `0.00 mm`). `mount_pitch`: `32.00` vs `32.00 mm` (Δ = `0.00 mm`). `flange_t`: `5.00` vs `5.00 mm` (Δ = `0.00 mm`). Axial length: `63.00` → `45.00 mm` (`−18.00 mm`). |
| Z-axis rod vs. leadscrew datum | **PASS** | `Z-004` (`Z_Motor_v1.1`) leadscrew = `22.50 mm` from rear inner frame face; `Z-006` (`Z_Shaft_Clamp_v1.2`) rod center = `23.75 mm` (`1.25 mm` intentional offset matching Tech2C geometry). |
| XY belt-plane alignment | **WARN** | `XY-003` (`XY_Idler`) slot centers = `9.50` & `23.50 mm` (**`14.00 mm`** gap). `XY-004` (`XY_Joiner_v1.1`) idler axles = **`13.00 mm`** gap (**`1.00 mm`** delta — check washers/spacers). |
| Fastener reconciliation (`assembly.yaml` ↔ `BOM.csv`) | **PASS** | Active totals generated programmatically from `assembly.yaml` into `BOM.csv` and `Assembly.md` (no manual drift possible). |
| Screw length vs. flange + T-nut | **PASS (STL)** | `M5×10` used on `5.00 mm` flanges (`Z-001/003/004/005/006/008`, `XY-001..003`, `XY-006/007`, `BED-001`) → `5.00 mm` protrusion fits standard 2020 T-nut (`~5–6 mm` slot depth). Verify `M3` lengths on `XY-004`/`HE-001` nut traps during test fit. |
| Hole-to-connection coverage | **PASS** | All detected cylindrical holes on active parts mapped to hardware, shared axles, or documented as optional/unused (e.g., `HE-001` probe holes `H1..H4`, `XY-009` central optional holes `H14/H16`). |
| Reference travel feasibility (`EST`) | **EST ONLY** | Inside reference `300 × 303 × 308 mm` inner frame: `est_max_x_travel ≈ 217 mm` ≥ `200 mm` firmware `X_BED_SIZE`. **Must be re-run once physical frame/rod cut lengths are measured.** |
| CAD source unit traps | **WARN** | `cad/hardware/sources/mcmaster/6627T67_Stepper Motor.STEP` is in **inches**; `cad/hardware/sources/RAMPs14.stp` is in **meters**. Use `mm` equivalents when assembling. |
| Mirror / asymmetry check | **PASS** | `XY-001` (`20.88 cm³`) and `XY-002` (`21.77 cm³`) verified as distinct non-mirror STLs (different pulley offsets). `Z-001` has a minor `0.25 mm` clamp-hole asymmetry (`-72.75` vs `-43.50` around `-58.00`). |

## Confidence by Subassembly

| Subassembly | Dimensional Confidence | Global Pose Confidence | Blocker |
| --- | --- | --- | --- |
| `Z-003` printed-bushing carriage | **High (`CAD`)** | Medium (`EST` frame) | Confirm `12.45 mm` physical sliding fit (Q6) |
| Z axis (`Z-001..008`, `BED-001`) | **High (`STL`/`CAD`)** | Low–Medium (`EST`) | Frame cut lengths (Q1), rod lengths (Q2), leadscrew pitch (Q3) |
| XY motion (`XY-001..011`) | **High (`STL`/`CAD`)** | Low–Medium (`EST`) | Frame W×D (Q1), X-rod OD (Q2), F623ZZ vs 623ZZ (Q7), 1.00 mm belt gap (Q8) |
| Hotend (`HE-001..004`) | **High (`STL`)** | Medium (`EST`) | Verify heatsink fan size (Q12) |
| Bowden & spool (`HE-005..008`) | **Medium (`STL`, 1 non-wt)** | `UNKNOWN` | Confirm vs. pink extruder in `9.29.15 PM (1).jpeg` (Q9) |
| Frame & enclosures (`FRM-xxx`, `EL-xxx`) | **Low (`UNKNOWN`)** | Low (`EST`) | Extrusion cut lengths (Q1), missing STLs (Q4), board/PSU specs (Q5) |

> **Honest completeness statement:** Per the brief, this documentation is **complete at the part-interface level** (every STL and CAD file measured, mapped, and verified), but **NOT yet sufficient to rebuild the exact global frame assembly without measuring the physical frame, smooth rods, leadscrew pitch, and missing corner/enclosure brackets** listed in [`OpenQuestions.md`](OpenQuestions.md).
