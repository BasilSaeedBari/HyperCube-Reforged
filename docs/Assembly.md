# Assembly Guide & Subassembly Stack-Up

> [!NOTE]
> **Partially superseded (2026-12-30):** This reverse-engineered guide retains original measurements, but frame envelope (`380 × 343 × 350 mm` bare outer 2020), X smooth rods (`8 mm` + `XY_Joiner_8mm_v1.1`), bed side rails (`285 mm`), and Z-carriage bore (`12.50 mm` in `cad/retrofits/z_bushing/`) are superseded by [`cad/assembly/README_APPROX_AND_OPEN.md`](../cad/assembly/README_APPROX_AND_OPEN.md) and [`manifest/parts.yaml`](../manifest/parts.yaml).

Build order progresses from the **2020 frame** outward through **Z axis & bed**, **XY gantry & CoreXY belts**, **hotend carriage**, and **electronics**. Frame envelope (`DIM`, user-supplied HyperCube BOM for `X200 × Y200 × Z155`): **340 × 343 × 350 mm** outer (`300 × 303 × 310 mm` inner), with `400 mm` Z rods protruding ~50–70 mm above the top rail (confirmed visually in `references/photos/my_printer/9.29.16 PM (1).jpeg`).

![Assembly orthographic and isometric views](renders/assembly_views.png)

---

## 0. Recommended Print Settings (`DIM` — User-Supplied BOM)

- **Perimeters:** `3`
- **Top / Bottom layers:** `3`
- **Layer height:** `0.2 mm` (or better)
- **Infill:** `50%`
- **Supports:** None required
- **Quantities:** Print `1` of every `original/tech2c/stl/` part except: `2× Z_Carriage_v1.1`, `4× Z_Carriage_Clamp_v1.1`, `4× Z_Shaft_Clamp_v1.2`, `2× XY_Clamp_v1.1`, `2× XY_Joiner_v1.1`, `2× XY_Idler`, `3× Y_Shaft_Clamp`, `4× Bed_Support_v1.1`, `2× Dual_Bushing_Holder`. *(For the redesigned `Z-003` printed compliant-bushing carriage, print `2×` and follow the extrusion-width/seam tuning in `docs/print_logs/2026-12-28_z_bushing_v1/`.)*

---

## 1. Frame (`FRM-xxx`) — User-Supplied Cut List (`DIM`)

- **Profile:** Silver anodized **T-Slot 2020 (Slot/Type 6)** (`20.00 mm` verified across `XY-001..003`, `Z-004..006`).
- **Cut list (X200 × Y200 × Z155):**
  - `4 × 340 mm` (X rails)
  - `4 × 303 mm` (Y rails)
  - `4 × 350 mm` (Z vertical columns)
  - `2 × 285 mm` (Bed carriage side rails)
  - `1 × 135 mm` (Bed carriage rear cross-member → `155.00 mm` Z-rod spacing)
- **Outer corner joints:** BOM specifies **`30× 20×20 mm` aluminum corner brackets**; your physical printer (`references/photos/my_printer/9.29.16 PM.jpeg`, marked `"L"`/`"Z"`) substitutes **white printed corner brackets** (**no STL present**).
- **Bed carriage frame:** `2× 285 mm` + `1× 135 mm` joined with **white printed bed-frame corner brackets** (`9.29.16 PM (2).jpeg`, **no STL present**).

---

## 2. Z Axis & Bed Carriage (`Z-001..008`, `BED-001`)

### Drop-in Redesign Verification: `Z-001` (Original) → `Z-003` (Printed Compliant Bushing)

![Z carriage drop-in comparison](renders/z_carriage_comparison.png)

| Interface Parameter | `Z-001` Original (`STL`) | `Z-003` Redesign (`CAD`/`STL`) | Delta | Result |
| --- | ---: | ---: | ---: | --- |
| Mounting flange to rod center (`rod_offset`) | `12.00 mm` | `12.00 mm` | **`0.00 mm`** | Exact match |
| M5 mount hole pitch | `32.00 mm` | `32.00 mm` | **`0.00 mm`** | Exact match |
| Mounting flange thickness | `5.00 mm` | `5.00 mm` | **`0.00 mm`** | Exact match |
| M5 hole diameter | `5.30 mm` | `5.40 mm` (teardrop) | `+0.10 mm` | Clearance OK |
| Axial carriage length | `63.00 mm` | `45.00 mm` | **`−18.00 mm`** | Shorter; verify stiffness |
| Linear bearing | `1× LM12LUU` (12×21×57 mm) + `2× Z-002` | Integrated 12-tooth compliant bushing (`bore_d = 12.45 mm`) | Eliminated | Drop-in |

### Measured Z Alignment Stack-Up (from rear inner frame face `Y = Y_IN_MAX`)

1. **`Z-004` (`Z_Motor_v1.1.stl`):** Mounts to bottom rear 2020 (`65.00 mm` M5 pitch); places leadscrew axis **`22.50 mm`** in front of inner frame face.
2. **`Z-006` (`Z_Shaft_Clamp_v1.2.stl`, qty 4):** Top & bottom of rear 2020 rails; places **12 mm** Z smooth rod axis **`23.75 mm`** in front of inner frame face (`bore = 12.30 mm`).
3. **`Z-005` (`Z_nut_mount_v1.1.stl`):** Mounts to rear face of bed 2020 rail (`27.00 mm` M5 pitch); holds T8 brass flanged nut (`22.00 mm` OD, `10.20 mm` barrel, 4× M3 on `16.00 mm` BCD). Offset from bed rail face to leadscrew center = **`16.00 mm`**.
4. **Bed mounting (`Z-001` / `Z-003`):** Bolts to bed 2020 cross-member via `2× M5×10` + T-nut per carriage (`32.00 mm` pitch). **Photo observation (`9.29.16 PM (2)`):** Left bed rail cut end sits right beside the carriage with a silver T-nut visible inside the front T-slot, and original `Z-002` clamps are currently **zip-tied** rather than bolted with M3×20 screws.
5. **Bed leveling (`BED-001`, qty 4):** 4× brackets + M3×30 screws, springs, and wing/thumb nuts.

---

## 3. XY Gantry & CoreXY Belt Path (`XY-001..011`)

- **Y smooth rods:** **`2 × Ø8 × 300 mm`** hardened steel (`Y_Shaft_Clamp` measured bore **`8.20 mm`**). Supported at front-left by `XY-007` (extended `29.75 mm` pitch to clear `XY-001`) and at the other three corners by `XY-006` (`22.50 mm` pitch).
- **Y bearings:** User-supplied BOM specifies **`2× LM8LUU`** (`8×15×45 mm` long type) clamped in `XY-004` + `XY-005` (`15.45 mm` cradle, `40 mm` length). *(NOTE: `cad/hardware/sources/LM8UU.STEP` and `cad/hardware/vitamins/lm8uu.sc` are shorter `LM8UU` `24 mm` bearings — flagged in `OpenQuestions.md`.)*
- **X smooth tubes:** **`2 × Ø10 × 360 mm`** anodized aluminum or carbon fiber tube, stacked vertically at **`51.50 mm` center-to-center pitch** (`±25.75 mm` in both `XY-004` and `XY-009`). `XY-004` bore measures **`10.30 mm`**. `XY-011` (`Dual_bushing_holder`) has OD `15.00 mm` / ID `12.30 mm` for **`10×12×20 mm` copper-alloy bushings** (or `Igus JSM-1012-10` for CF).
- **Belt planes (`WARN` — 1.00 mm offset!):**
  - `XY-003` (`XY_Idler`) upper slot `Z = [19.00, 28.00]` (center `23.50 mm`), lower slot `Z = [5.00, 14.00]` (center `9.50 mm`) → **`14.00 mm` plane gap**.
  - `XY-004` (`XY_Joiner_v1.1`) idler axles at local `Z = 18.75` and `31.75` → **`13.00 mm` plane gap**.
  - On your printer (`9.29.15 PM.jpeg`), the **upper belt is GREEN** and the **lower belt is BLACK**.
  - Ordered CoreXY path (upper GREEN belt):
    `XY-001 (motor L)` → `XY-003 (rear L idler)` → `XY-004 L (deflect)` → `XY-009 (belt clamp)` → `XY-004 R (deflect)` → `XY-003 (rear R idler)` → `XY-001` return.
  - Lower BLACK belt mirrors the path driven by `XY-002 (motor R)`.
  - Total belt length per loop = `UNKNOWN` (depends on measured frame X × Y cut lengths).
- **Motor pulley:** `cad/hardware/vitamins/gt2_20t_pulley.sc` specifies **20T GT2**, `2 mm` pitch, `6 mm` belt width, `PD = 12.73 mm`, `OD = 12.22 mm`, `5 mm` shaft bore.

---

## 4. Hotend & Extruder (`HE-001..008`)

- **Currently installed (`9.29.24 PM.jpeg`):** `XY-009` → `HE-001` (white, 4× M3×12 on `17.0 × 19.0 mm` pattern) → `E3D V6` hotend clamped by `HE-002` (white, 2× M3×25 on `26.00 mm` pitch, `16.20/12.20 mm` groove) + heatsink fan + `5015` radial blower.
- **Not installed on your printer (`9.29.24 PM.jpeg`):** `HE-003` (inductive probe mount) and `HE-004` (part-cooling fan duct).
- **Verify:** `HE-005..007` (Bowden extruder) vs. the **pink** extruder mount visible in `9.29.15 PM (1).jpeg`, and `HE-008` (spool axle clamp).

---

## 5. Electronics (`EL-xxx`)

- **Mainboard (`9.29.16 PM (1).jpeg`):** **RAMPS 1.4 + Arduino Mega** (`cad/hardware/vitamins/ramps14.sc`) housed in an un-modeled **pink** printed enclosure on the side column. *(Conflicts with `original/tech2c/firmware/Configuration.h`, which specifies `BOARD_BIGTREE_SKR_V1_3`.)*
- **LCD (`9.29.20 PM.jpeg`):** Red PCB **RepRapDiscount 2004 Smart Controller** (mount/case not modeled).
- **PSU (`9.29.17 PM (1).jpeg`):** Silver perforated switching power supply mounted beside the frame.

---

## 6. Reconciled Active Fastener Totals (Matches `assembly.yaml` & `BOM.csv`)

Totals cover **active + redesign_target (`Z-003`) + reference_verify (`HE-005..008`)** printed parts, excluding legacy `Z-001`/`Z-002`, optional `HE-003`/`HE-004`, frame corner brackets (no STL), and internal COTS fasteners:

| Screw | Total Qty |
| --- | ---: |
| `M3x10` | 22 |
| `M3x12` | 12 |
| `M3x16` | 25 |
| `M3x20` | 4 |
| `M3x25` | 4 |
| `M3x30` | 5 |
| `M3x40` | 2 |
| `M4x20` | 1 |
| `M5x10` | 37 |

| Nut / T-Nut | Total Qty |
| --- | ---: |
| `M3 Nyloc` | 6 |
| `M3 hex nut` | 48 |
| `M3 wing/thumb nut` | 4 |
| `M4 hex nut` | 1 |
| `M5 T-nut` | 37 |
