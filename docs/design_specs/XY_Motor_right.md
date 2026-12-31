# XY-002 — `XY_Motor_right` Design Spec

> **Status / Qty:** `1 (active)` | **Source STL:** `original/tech2c/stl/XY_Motor_right.stl` | **Existing `.sc` counterpart:** `cad/as_built/printed_parts/XY_Motor_right.sc` | **Tag baseline:** `STL` (measured by `Vernier` via `trimesh`)

---

## 1. Purpose, Location & Mating Hardware

- **Purpose:** Mounts the right CoreXY NEMA 17 stepper motor driving the **lower BLACK** belt (`Z = 275.0 mm`). Distinct **non-mirror** part from `XY_Motor_left` (`vol = 21,765.7` vs `20,881.8 mm³`).
- **Location in printer:** Top front-right corner of bare 2020 frame (`Z_top = y_rod_z - 19.5 = 262.50 mm`).
- **Mating parts & hardware:**
- `Rail_2020_X/Y` front-right (`2× M5×10` + T-nuts)
- `NEMA 17` (`4× M3×10`, `31×31 mm`)
- `20T GT2` pulley (lower black belt)
- **Inferred / unconfirmed details:** Confirmed olive green in `9.29.20 PM.jpeg`.

## 2. Source Metadata & Coordinate Frame

| Field | Value | Source |
|---|---|---|
| Source file | `original/tech2c/stl/XY_Motor_right.stl` | `STL` |
| SHA-256 | `bf3109eab726aa3d556ada952447458cfca9876007d9b04095b03d4115922575` | `STL` |
| Licence | unknown — verify upstream Tech2C (Thingiverse 1752766) | `DIM` |
| Units | `mm` (verified vs. standard fasteners / rods / 2020) | `STD`/`STL` |
| Origin | `[0, 0, 0]` = native STL coordinate origin (bbox min `[-46.50, -27.50, 0.00]` mm) | `STL` |
| Axes | Right-handed (`+X`, `+Y`, `+Z` as stored in STL; print bed rests at `Z = 0.00 mm`) | `STL` |
| Converted-mesh `.sc` | `cad/as_built/printed_parts/XY_Motor_right.sc` (`0` user parameters if converted mesh) | `CAD` |

## 3. Global Mesh Properties

| Property | Measured Value | Source |
|---|---|---|
| Bounding box min (`X, Y, Z`) | `[-46.50, -27.50, 0.00] mm` | `STL` |
| Bounding box max (`X, Y, Z`) | `[23.50, 26.50, 31.00] mm` | `STL` |
| Extents (`ΔX × ΔY × ΔZ`) | **`70.00 × 54.00 × 31.00 mm`** | `STL` |
| Volume | **`21,765.7 mm³`** (`21.77 cm³`) | `STL` |
| Surface area | `10,276.6 mm²` | `STL` |
| Center of mass | `[-11.88, 3.31, 8.37] mm` | `STL` |
| Triangles / vertices | `5,800` tris / `2,886` verts | `STL` |
| Shells / Euler | `1` shell(s) / Euler `-14` | `STL` |
| Watertight / non-manifold edges | **`True`** / `0` non-manifold edges | `STL` |

## 4. Dimensioned Drawings & Isometric Views

![Dimensioned Top, Front, Side and Section A-A drawing of XY_Motor_right](images/XY_Motor_right_drawing.png)

![Solid shaded dual-angle isometric views of XY_Motor_right](images/XY_Motor_right_iso.png)

## 5. Measured Features (Every Detected Loop, Cradle, Wall & Chamfer)

### 5.1 Holes, Hex Nut Traps & Slots / Pockets (Dense Orthogonal Slicing)

| ID | Type | Axis | Center (mm) | Measured Size | Depth & Span (mm) | Thru/Blind | Likely Design Intent (Tag) | Source |
|---|---|---|---|---|---|---|---|---|
| `F1` | Circular hole/bore | `X` | Y=`16.50`, Z=`11.00` | Ø`5.30` mm | `5.00` (`-26.51..-21.51`) | Blind / internal | M5 clearance (5.3–5.5 mm) (`STD`) | `STL` |
| `F2` | Circular hole/bore | `X` | Y=`16.50`, Z=`23.25` | Ø`5.30` mm | `5.00` (`-26.51..-21.51`) | Blind / internal | M5 clearance (5.3–5.5 mm) (`STD`) | `STL` |
| `F3` | Slot / pocket / inner loop | `Y` | X=`-36.49`, Z=`15.00` | `6.50 × 22.00` mm | `5.00` (`1.50..6.51`) | Blind / internal | M3 SHCS head / M3 nut pocket / 6 mm boss (`EST`) | `STL` |
| `F4` | Circular hole/bore | `Z` | X=`-13.50`, Y=`-21.50` | Ø`3.30` mm | `5.51` (`0.48..5.98`) | Blind / internal | M3 clearance (3.2–3.4 mm) (`STD`) | `STL` |
| `F5` | Circular hole/bore | `Z` | X=`-13.50`, Y=`9.50` | Ø`3.30` mm | `5.51` (`0.48..5.98`) | Blind / internal | M3 clearance (3.2–3.4 mm) (`STD`) | `STL` |
| `F6` | Circular hole/bore | `Z` | X=`2.00`, Y=`-6.00` | Ø`22.20` mm | `5.51` (`0.48..5.98`) | Blind / internal | NEMA 17 pilot (Ø22 mm) / T8 nut flange (Ø22 mm) (`STD`) | `STL` |
| `F7` | Circular hole/bore | `Z` | X=`17.50`, Y=`-21.50` | Ø`3.30` mm | `5.51` (`0.48..5.98`) | Blind / internal | M3 clearance (3.2–3.4 mm) (`STD`) | `STL` |
| `F8` | Circular hole/bore | `Z` | X=`17.50`, Y=`9.50` | Ø`3.30` mm | `5.51` (`0.48..5.98`) | Blind / internal | M3 clearance (3.2–3.4 mm) (`STD`) | `STL` |

### 5.2 Partial Cylindrical Cradles, Rod Seats & Large Fillets

| ID | Surface | Axis | Center (mm) | Measured Ø (R) | Axial Span (mm) | Coverage | Fit RMSE | Source |
|---|---|---|---|---|---|---|---|---|
| `C1` | Concave cradle/bore | `Z` | X=`2.00`, Y=`-6.00` | Ø`22.20` (`R=11.10`) | `5.50` (`0.50..6.00`) | `78.7°` | `0.000` | `STL` |
| `C2` | Concave cradle/bore | `Z` | X=`2.00`, Y=`-6.00` | Ø`22.20` (`R=11.10`) | `5.50` (`0.50..6.00`) | `78.7°` | `0.000` | `STL` |
| `C3` | Concave cradle/bore | `Z` | X=`2.00`, Y=`-6.00` | Ø`22.20` (`R=11.10`) | `5.50` (`0.50..6.00`) | `78.7°` | `0.000` | `STL` |
| `C4` | Concave cradle/bore | `Z` | X=`2.00`, Y=`-6.00` | Ø`22.20` (`R=11.10`) | `5.50` (`0.50..6.00`) | `78.7°` | `0.000` | `STL` |

### 5.3 Major Axis-Aligned Planar Faces (Walls, Flanges & Steps)

| Facing | Plane Coordinate | Area | Bounding Span (mm) | Source |
|---|---|---|---|---|
| `+X` | `X = -21.50` mm | `456.4` mm² | `X[-21.5..-21.5] Y[-21.5..21.5] Z[6.0..31.0]` | `STL` |
| `+X` | `X = -19.50` mm | `287.0` mm² | `X[-19.5..-19.5] Y[-21.5..1.5] Z[6.0..31.0]` | `STL` |
| `+X` | `X = 23.50` mm | `269.5` mm² | `X[23.5..23.5] Y[-27.5..21.5] Z[0.5..6.0]` | `STL` |
| `-X` | `X = -26.50` mm | `979.9` mm² | `X[-26.5..-26.5] Y[-21.5..26.5] Z[0.5..31.0]` | `STL` |
| `-X` | `X = -46.50` mm | `152.5` mm² | `X[-46.5..-46.5] Y[1.5..6.5] Z[0.5..31.0]` | `STL` |
| `-X` | `X = -33.24` mm | `55.0` mm² | `X[-33.2..-33.2] Y[1.5..6.5] Z[9.5..20.5]` | `STL` |
| `+Y` | `Y = 26.50` mm | `602.5` mm² | `X[-26.5..3.5] Y[26.5..26.5] Z[0.5..31.0]` | `STL` |
| `+Y` | `Y = 6.50` mm | `478.0` mm² | `X[-46.5..-26.5] Y[6.5..6.5] Z[0.5..31.0]` | `STL` |
| `+Y` | `Y = 21.50` mm | `110.0` mm² | `X[3.5..23.5] Y[21.5..21.5] Z[0.5..6.0]` | `STL` |
| `-Y` | `Y = 1.50` mm | `478.0` mm² | `X[-46.5..-26.5] Y[1.5..1.5] Z[0.5..31.0]` | `STL` |
| `-Y` | `Y = 21.50` mm | `312.5` mm² | `X[-21.5..3.5] Y[21.5..21.5] Z[6.0..31.0]` | `STL` |
| `-Y` | `Y = -27.50` mm | `247.5` mm² | `X[-21.5..23.5] Y[-27.5..-27.5] Z[0.5..6.0]` | `STL` |
| `+Z` | `Z = 6.00` mm | `1737.8` mm² | `X[-21.5..23.5] Y[-27.5..21.5] Z[6.0..6.0]` | `STL` |
| `+Z` | `Z = 31.00` mm | `225.0` mm² | `X[-46.5..-21.5] Y[1.5..26.5] Z[31.0..31.0]` | `STL` |
| `+Z` | `Z = 4.00` mm | `27.5` mm² | `X[-39.2..-33.8] Y[1.5..6.5] Z[4.0..4.0]` | `STL` |
| `-Z` | `Z = -0.00` mm | `2066.2` mm² | `X[-46.0..23.0] Y[-27.0..26.0] Z[0.0..0.0]` | `STL` |
| `-Z` | `Z = 26.00` mm | `27.5` mm² | `X[-39.2..-33.8] Y[1.5..6.5] Z[26.0..26.0]` | `STL` |

### 5.4 Major Angled Planar Faces (Chamfers, Gussets & Ramps)

| Center (X, Y, Z mm) | Unit Normal | Angle from Z | Area | Source |
|---|---|---|---|---|
| `-9.00, 24.00, 18.50` | `[0.707, 0.0, 0.707]` | `45.0°` | `176.8` mm² | `STL` |
| `-24.00, -10.00, 18.50` | `[0.0, -0.736, 0.677]` | `47.4°` | `169.9` mm² | `STL` |
| `-20.50, -9.99, 18.49` | `[0.0, -0.736, 0.677]` | `47.4°` | `67.9` mm² | `STL` |
| `23.25, -3.00, 0.25` | `[0.707, 0.0, -0.707]` | `45.0°` | `34.3` mm² | `STL` |
| `1.00, -27.25, 0.25` | `[0.0, -0.707, -0.707]` | `45.0°` | `31.5` mm² | `STL` |
| `-26.25, 2.34, 0.25` | `[-0.707, 0.0, -0.707]` | `45.0°` | `30.4` mm² | `STL` |
| `-11.50, 26.25, 0.25` | `[0.0, 0.707, -0.707]` | `45.0°` | `20.9` mm² | `STL` |

## 6. Reference Photos

- [`references/photos/my_printer/WhatsApp Image 2026-12-29 at 9.29.20 PM.jpeg`](../../references/photos/my_printer/WhatsApp%20Image%202026-12-29%20at%209.29.20%20PM.jpeg)
- [`references/photos/tech2c_original/Right_motor.jpg`](../../references/photos/tech2c_original/Right_motor.jpg)
- [`references/photos/tech2c_original/Right_motor2.jpg`](../../references/photos/tech2c_original/Right_motor2.jpg)

## 7. Suggested SolidCraft Modelling Order & Editable Parameters

### Modelling Order
1. Same parametric family as `XY_Motor_left`, with opposite hand AND `12 mm` vertical belt-plane offset (`Y` offset `-6.0` vs `+6.0 mm`).

### Recommended Editable Parameters (for Parametric Rebuild / Web Configurator)
- `hand` (`left`/`right`)
- `belt_plane_z_off` (`12.0–14.0 mm` vertical step)
- `motor_pitch` (`31.00 mm`)

## 8. Critical Fits, Print Orientation & Open Questions

- **Critical fits:** Do NOT mirror `XY_Motor_left` — pulley/slot offset differs by `12 mm`!
- **Print orientation:** Motor deck flat on bed (`Z = 0`); no supports.
- **Open questions:**
- Consider unifying `XY_Motor_left` & `XY_Motor_right` into one parametric model with `hand` and `belt_plane` parameters.

## 9. Acceptance Checks (Target Rebuild vs. Source STL)

| Check | Target Value | Allowed Tolerance |
|---|---|---|
| Bounding box (`ΔX × ΔY × ΔZ`) | `70.00 × 54.00 × 31.00 mm` | `±0.05 mm` per axis |
| Volume | `21,765.7 mm³` | `±1.0%` (`21,548.0..21,983.4 mm³`) |
| Primary holes / bores | `X` (16.50, 11.00) Ø5.30, `X` (16.50, 23.25) Ø5.30, `Z` (-13.50, -21.50) Ø3.30, `Z` (-13.50, 9.50) Ø3.30, `Z` (2.00, -6.00) Ø22.20, `Z` (17.50, -21.50) Ø3.30 | Center `±0.05 mm`, Ø `±0.05 mm` |
| Max surface deviation vs. STL | `original/tech2c/stl/XY_Motor_right.stl` | **`≤ 0.10 mm`** (95th pct `≤ 0.05 mm`; excl. intentional bug-fixes like non-manifold repair) |
| Watertightness | Single closed solid | `closed = true`, `0` non-manifold edges |

*Self-test note:* Primary envelope, plane heights, bore diameters, centers, and cross-section profile are fully specified across Sections 3–5 and both embedded images. Minor decorative corner radii `< 1.5 mm` not flagged in §5.2 should be matched visually against the Top/Front/Side drawings (`images/XY_Motor_right_drawing.png`) and verified by the `≤ 0.10 mm` surface-deviation check.
