# XY-001 — `XY_Motor_left` Design Spec

> **Status / Qty:** `1 (active)` | **Source STL:** `original/tech2c/stl/XY_Motor_left.stl` | **Existing `.sc` counterpart:** `cad/as_built/printed_parts/XY_Motor_left.sc` | **Tag baseline:** `STL` (measured by `Vernier` via `trimesh`)

---

## 1. Purpose, Location & Mating Hardware

- **Purpose:** Mounts the left CoreXY NEMA 17 stepper motor driving the **upper GREEN** belt (`Z = 289.0 mm`). Distinct **non-mirror** geometry from `XY_Motor_right`!
- **Location in printer:** Top front-left corner of bare 2020 frame (`Z_top = y_rod_z - 7.5 = 274.50 mm`).
- **Mating parts & hardware:**
- `Rail_2020_X/Y` front-left (`2× M5×10` + T-nuts)
- `Y_Shaft_Clamp_Left_Motor` (concentric M5)
- `NEMA 17` (`4× M3×10`, `31×31 mm`)
- `20T GT2` pulley (upper green belt)
- **Inferred / unconfirmed details:** Confirmed olive green in `9.29.17 PM.jpeg` (motor has rear cylindrical brass cap/damper, `APPROX`).

## 2. Source Metadata & Coordinate Frame

| Field | Value | Source |
|---|---|---|
| Source file | `original/tech2c/stl/XY_Motor_left.stl` | `STL` |
| SHA-256 | `5358701eb7da9c1089e28c9f99c8ee08a6bdbf8c334533f0de0eef9e9413f6aa` | `STL` |
| Licence | unknown — verify upstream Tech2C (Thingiverse 1752766) | `DIM` |
| Units | `mm` (verified vs. standard fasteners / rods / 2020) | `STD`/`STL` |
| Origin | `[0, 0, 0]` = native STL coordinate origin (bbox min `[-46.50, -26.50, 0.00]` mm) | `STL` |
| Axes | Right-handed (`+X`, `+Y`, `+Z` as stored in STL; print bed rests at `Z = 0.00 mm`) | `STL` |
| Converted-mesh `.sc` | `cad/as_built/printed_parts/XY_Motor_left.sc` (`0` user parameters if converted mesh) | `CAD` |

## 3. Global Mesh Properties

| Property | Measured Value | Source |
|---|---|---|
| Bounding box min (`X, Y, Z`) | `[-46.50, -26.50, 0.00] mm` | `STL` |
| Bounding box max (`X, Y, Z`) | `[23.50, 27.50, 31.00] mm` | `STL` |
| Extents (`ΔX × ΔY × ΔZ`) | **`70.00 × 54.00 × 31.00 mm`** | `STL` |
| Volume | **`20,881.8 mm³`** (`20.88 cm³`) | `STL` |
| Surface area | `10,186.5 mm²` | `STL` |
| Center of mass | `[-12.55, -2.84, 8.57] mm` | `STL` |
| Triangles / vertices | `5,852` tris / `2,912` verts | `STL` |
| Shells / Euler | `1` shell(s) / Euler `-14` | `STL` |
| Watertight / non-manifold edges | **`True`** / `0` non-manifold edges | `STL` |

## 4. Dimensioned Drawings & Isometric Views

![Dimensioned Top, Front, Side and Section A-A drawing of XY_Motor_left](images/XY_Motor_left_drawing.png)

![Solid shaded dual-angle isometric views of XY_Motor_left](images/XY_Motor_left_iso.png)

## 5. Measured Features (Every Detected Loop, Cradle, Wall & Chamfer)

### 5.1 Holes, Hex Nut Traps & Slots / Pockets (Dense Orthogonal Slicing)

| ID | Type | Axis | Center (mm) | Measured Size | Depth & Span (mm) | Thru/Blind | Likely Design Intent (Tag) | Source |
|---|---|---|---|---|---|---|---|---|
| `F1` | Circular hole/bore | `X` | Y=`-16.50`, Z=`11.00` | Ø`5.30` mm | `3.00` (`-24.51..-21.51`) | Blind / internal | M5 clearance (5.3–5.5 mm) (`STD`) | `STL` |
| `F2` | Circular hole/bore | `X` | Y=`-16.50`, Z=`23.25` | Ø`5.30` mm | `5.00` (`-26.51..-21.51`) | Blind / internal | M5 clearance (5.3–5.5 mm) (`STD`) | `STL` |
| `F3` | Slot / pocket / inner loop | `Y` | X=`-36.49`, Z=`15.00` | `6.50 × 22.00` mm | `5.00` (`-6.51..-1.50`) | Blind / internal | M3 SHCS head / M3 nut pocket / 6 mm boss (`EST`) | `STL` |
| `F4` | Circular hole/bore | `Z` | X=`-13.50`, Y=`-9.50` | Ø`3.30` mm | `5.51` (`0.48..5.98`) | Blind / internal | M3 clearance (3.2–3.4 mm) (`STD`) | `STL` |
| `F5` | Circular hole/bore | `Z` | X=`-13.50`, Y=`21.50` | Ø`3.30` mm | `5.51` (`0.48..5.98`) | Blind / internal | M3 clearance (3.2–3.4 mm) (`STD`) | `STL` |
| `F6` | Circular hole/bore | `Z` | X=`2.00`, Y=`6.00` | Ø`22.20` mm | `5.51` (`0.48..5.98`) | Blind / internal | NEMA 17 pilot (Ø22 mm) / T8 nut flange (Ø22 mm) (`STD`) | `STL` |
| `F7` | Circular hole/bore | `Z` | X=`17.50`, Y=`-9.50` | Ø`3.30` mm | `5.51` (`0.48..5.98`) | Blind / internal | M3 clearance (3.2–3.4 mm) (`STD`) | `STL` |
| `F8` | Circular hole/bore | `Z` | X=`17.50`, Y=`21.50` | Ø`3.30` mm | `5.51` (`0.48..5.98`) | Blind / internal | M3 clearance (3.2–3.4 mm) (`STD`) | `STL` |

### 5.2 Partial Cylindrical Cradles, Rod Seats & Large Fillets

| ID | Surface | Axis | Center (mm) | Measured Ø (R) | Axial Span (mm) | Coverage | Fit RMSE | Source |
|---|---|---|---|---|---|---|---|---|
| `C1` | Concave cradle/bore | `Z` | X=`2.00`, Y=`6.00` | Ø`22.20` (`R=11.10`) | `5.50` (`0.50..6.00`) | `78.7°` | `0.000` | `STL` |
| `C2` | Concave cradle/bore | `Z` | X=`2.00`, Y=`6.00` | Ø`22.20` (`R=11.10`) | `5.50` (`0.50..6.00`) | `78.7°` | `0.000` | `STL` |
| `C3` | Concave cradle/bore | `Z` | X=`2.00`, Y=`6.00` | Ø`22.20` (`R=11.10`) | `5.50` (`0.50..6.00`) | `78.7°` | `0.000` | `STL` |
| `C4` | Concave cradle/bore | `Z` | X=`2.00`, Y=`6.00` | Ø`22.20` (`R=11.10`) | `5.50` (`0.50..6.00`) | `78.7°` | `0.000` | `STL` |

### 5.3 Major Axis-Aligned Planar Faces (Walls, Flanges & Steps)

| Facing | Plane Coordinate | Area | Bounding Span (mm) | Source |
|---|---|---|---|---|
| `+X` | `X = -21.50` mm | `456.4` mm² | `X[-21.5..-21.5] Y[-21.5..21.5] Z[6.0..31.0]` | `STL` |
| `+X` | `X = -19.50` mm | `287.0` mm² | `X[-19.5..-19.5] Y[-1.5..21.5] Z[6.0..31.0]` | `STL` |
| `+X` | `X = 23.50` mm | `176.0` mm² | `X[23.5..23.5] Y[-4.5..27.5] Z[0.5..6.0]` | `STL` |
| `-X` | `X = -26.50` mm | `815.9` mm² | `X[-26.5..-26.5] Y[-26.5..21.5] Z[0.5..31.0]` | `STL` |
| `-X` | `X = -24.50` mm | `163.9` mm² | `X[-24.5..-24.5] Y[-22.5..-10.5] Z[0.5..16.0]` | `STL` |
| `-X` | `X = -46.50` mm | `152.5` mm² | `X[-46.5..-46.5] Y[-6.5..-1.5] Z[0.5..31.0]` | `STL` |
| `+Y` | `Y = -1.50` mm | `478.0` mm² | `X[-46.5..-26.5] Y[-1.5..-1.5] Z[0.5..31.0]` | `STL` |
| `+Y` | `Y = -21.50` mm | `331.2` mm² | `X[-21.5..5.0] Y[-21.5..-21.5] Z[6.0..31.0]` | `STL` |
| `+Y` | `Y = 27.50` mm | `247.5` mm² | `X[-21.5..23.5] Y[27.5..27.5] Z[0.5..6.0]` | `STL` |
| `-Y` | `Y = -26.50` mm | `657.0` mm² | `X[-26.5..10.0] Y[-26.5..-26.5] Z[0.5..31.0]` | `STL` |
| `-Y` | `Y = -6.50` mm | `478.0` mm² | `X[-46.5..-26.5] Y[-6.5..-6.5] Z[0.5..31.0]` | `STL` |
| `-Y` | `Y = -16.50` mm | `85.2` mm² | `X[5.0..20.5] Y[-16.5..-16.5] Z[0.5..6.0]` | `STL` |
| `+Z` | `Z = 6.00` mm | `1624.3` mm² | `X[-21.5..23.5] Y[-26.5..27.5] Z[6.0..6.0]` | `STL` |
| `+Z` | `Z = 31.00` mm | `225.0` mm² | `X[-46.5..-21.5] Y[-26.5..-1.5] Z[31.0..31.0]` | `STL` |
| `+Z` | `Z = 4.00` mm | `27.5` mm² | `X[-39.2..-33.8] Y[-6.5..-1.5] Z[4.0..4.0]` | `STL` |
| `-Z` | `Z = -0.00` mm | `1929.2` mm² | `X[-46.0..23.0] Y[-26.0..27.0] Z[0.0..0.0]` | `STL` |
| `-Z` | `Z = 26.00` mm | `27.5` mm² | `X[-39.2..-33.8] Y[-6.5..-1.5] Z[26.0..26.0]` | `STL` |
| `-Z` | `Z = 16.00` mm | `24.0` mm² | `X[-26.5..-24.5] Y[-22.5..-10.5] Z[16.0..16.0]` | `STL` |

### 5.4 Major Angled Planar Faces (Chamfers, Gussets & Ramps)

| Center (X, Y, Z mm) | Unit Normal | Angle from Z | Area | Source |
|---|---|---|---|---|
| `-8.25, -24.00, 18.50` | `[0.686, 0.0, 0.727]` | `43.3°` | `182.2` mm² | `STL` |
| `-24.00, 10.00, 18.50` | `[0.0, 0.736, 0.677]` | `47.4°` | `169.9` mm² | `STL` |
| `-20.50, 9.99, 18.49` | `[0.0, 0.736, 0.677]` | `47.4°` | `67.9` mm² | `STL` |
| `1.00, 27.25, 0.25` | `[0.0, 0.707, -0.707]` | `45.0°` | `31.5` mm² | `STL` |
| `-8.25, -26.25, 0.25` | `[0.0, -0.707, -0.707]` | `45.0°` | `25.5` mm² | `STL` |
| `23.25, 11.50, 0.25` | `[0.707, 0.0, -0.707]` | `45.0°` | `22.3` mm² | `STL` |
| `-26.25, 3.46, 0.25` | `[-0.707, 0.0, -0.707]` | `45.0°` | `21.6` mm² | `STL` |

## 6. Reference Photos

- [`references/photos/my_printer/WhatsApp Image 2026-12-29 at 9.29.17 PM.jpeg`](../../references/photos/my_printer/WhatsApp%20Image%202026-12-29%20at%209.29.17%20PM.jpeg)
- [`references/photos/tech2c_original/left_motor.jpg`](../../references/photos/tech2c_original/left_motor.jpg)
- [`references/photos/tech2c_original/left_motor2.jpg`](../../references/photos/tech2c_original/left_motor2.jpg)

## 7. Suggested SolidCraft Modelling Order & Editable Parameters

### Modelling Order
1. Corner bracket L-profile (`70.0 × 54.0 mm`) with `31.0 mm` tall vertical flange meeting `X = 20` and `Y = 20` rails.
2. Horizontal NEMA 17 mounting deck (`31×31 mm` M3 pattern, `Ø22.2 mm` pilot bore) offset vertically for the **upper** belt plane.
3. Stiffening side ribs + `2× M5` (`Ø5.3 mm`) frame mounting holes.

### Recommended Editable Parameters (for Parametric Rebuild / Web Configurator)
- `pulley_offset_y/z` — differentiates `XY_Motor_left` (upper belt) vs `XY_Motor_right` (lower belt)
- `motor_pitch` (`31.00 mm`), `pilot_d` (`22.20 mm`)
- `wall_t` (`5.0–6.0 mm`)

## 8. Critical Fits, Print Orientation & Open Questions

- **Critical fits:** Outer flange shifted flush onto `X = 20.00 mm` inner column face; concentric M5 with `Y_Shaft_Clamp_Left_Motor`.
- **Print orientation:** Motor deck flat on bed (`Z = 0`); no supports.
- **Open questions:**
- Verify identity & exact height of rear brass cap on left XY motor (`12 mm EST`).

## 9. Acceptance Checks (Target Rebuild vs. Source STL)

| Check | Target Value | Allowed Tolerance |
|---|---|---|
| Bounding box (`ΔX × ΔY × ΔZ`) | `70.00 × 54.00 × 31.00 mm` | `±0.05 mm` per axis |
| Volume | `20,881.8 mm³` | `±1.0%` (`20,673.0..21,090.6 mm³`) |
| Primary holes / bores | `X` (-16.50, 11.00) Ø5.30, `X` (-16.50, 23.25) Ø5.30, `Z` (-13.50, -9.50) Ø3.30, `Z` (-13.50, 21.50) Ø3.30, `Z` (2.00, 6.00) Ø22.20, `Z` (17.50, -9.50) Ø3.30 | Center `±0.05 mm`, Ø `±0.05 mm` |
| Max surface deviation vs. STL | `original/tech2c/stl/XY_Motor_left.stl` | **`≤ 0.10 mm`** (95th pct `≤ 0.05 mm`; excl. intentional bug-fixes like non-manifold repair) |
| Watertightness | Single closed solid | `closed = true`, `0` non-manifold edges |

*Self-test note:* Primary envelope, plane heights, bore diameters, centers, and cross-section profile are fully specified across Sections 3–5 and both embedded images. Minor decorative corner radii `< 1.5 mm` not flagged in §5.2 should be matched visually against the Top/Front/Side drawings (`images/XY_Motor_left_drawing.png`) and verified by the `≤ 0.10 mm` surface-deviation check.
