# XY-007 — `Y_Shaft_Clamp_Left_Motor` Design Spec

> **Status / Qty:** `1 (active)` | **Source STL:** `original/tech2c/stl/Y_Shaft_Clamp_Left_Motor.stl` | **Existing `.sc` counterpart:** `cad/as_built/printed_parts/Y_Shaft_Clamp_Left_Motor.sc` | **Tag baseline:** `STL` (measured by `Vernier` via `trimesh`)

---

## 1. Purpose, Location & Mating Hardware

- **Purpose:** Asymmetric variant of `Y_Shaft_Clamp` with extended `29.75 mm` M5 pitch (`-11.25..+18.50 mm`) to clear `XY_Motor_left`.
- **Location in printer:** Top front-left 2020 corner, sharing an M5 mounting point with `XY_Motor_left`.
- **Mating parts & hardware:**
- `Rail_2020_Y` (`2× M5`, asymmetric `29.75 mm` pitch)
- `XY_Motor_left`
- `Y rod` (`Ø8 mm`, `8.20 mm` bore)
- **Inferred / unconfirmed details:** Used in `HyperCube_AsBuilt.sc` concentric with `XY_Motor_left`.

## 2. Source Metadata & Coordinate Frame

| Field | Value | Source |
|---|---|---|
| Source file | `original/tech2c/stl/Y_Shaft_Clamp_Left_Motor.stl` | `STL` |
| SHA-256 | `c232b9115a4f932f00712a7830450dfe3b8b6297a2bb36c8908a73dba2627551` | `STL` |
| Licence | unknown — verify upstream Tech2C (Thingiverse 1752766) | `DIM` |
| Units | `mm` (verified vs. standard fasteners / rods / 2020) | `STD`/`STL` |
| Origin | `[0, 0, 0]` = native STL coordinate origin (bbox min `[-17.00, -6.10, 0.00]` mm) | `STL` |
| Axes | Right-handed (`+X`, `+Y`, `+Z` as stored in STL; print bed rests at `Z = 0.00 mm`) | `STL` |
| Converted-mesh `.sc` | `cad/as_built/printed_parts/Y_Shaft_Clamp_Left_Motor.sc` (`0` user parameters if converted mesh) | `CAD` |

## 3. Global Mesh Properties

| Property | Measured Value | Source |
|---|---|---|
| Bounding box min (`X, Y, Z`) | `[-17.00, -6.10, 0.00] mm` | `STL` |
| Bounding box max (`X, Y, Z`) | `[23.25, 11.00, 8.00] mm` | `STL` |
| Extents (`ΔX × ΔY × ΔZ`) | **`40.25 × 17.10 × 8.00 mm`** | `STL` |
| Volume | **`1,501.5 mm³`** (`1.50 cm³`) | `STL` |
| Surface area | `1,693.8 mm²` | `STL` |
| Center of mass | `[-0.44, 0.99, 2.93] mm` | `STL` |
| Triangles / vertices | `5,020` tris / `2,504` verts | `STL` |
| Shells / Euler | `1` shell(s) / Euler `-6` | `STL` |
| Watertight / non-manifold edges | **`True`** / `0` non-manifold edges | `STL` |

## 4. Dimensioned Drawings & Isometric Views

![Dimensioned Top, Front, Side and Section A-A drawing of Y_Shaft_Clamp_Left_Motor](images/Y_Shaft_Clamp_Left_Motor_drawing.png)

![Solid shaded dual-angle isometric views of Y_Shaft_Clamp_Left_Motor](images/Y_Shaft_Clamp_Left_Motor_iso.png)

## 5. Measured Features (Every Detected Loop, Cradle, Wall & Chamfer)

### 5.1 Holes, Hex Nut Traps & Slots / Pockets (Dense Orthogonal Slicing)

| ID | Type | Axis | Center (mm) | Measured Size | Depth & Span (mm) | Thru/Blind | Likely Design Intent (Tag) | Source |
|---|---|---|---|---|---|---|---|---|
| `F1` | Circular hole/bore | `X` | Y=`8.00`, Z=`4.75` | Ø`3.30` mm | `3.00` (`-3.51..-0.50`) | Blind / internal | M3 clearance (3.2–3.4 mm) (`STD`) | `STL` |
| `F2` | Circular hole/bore | `Z` | X=`-11.25`, Y=`0.00` | Ø`5.20` mm | `4.55` (`0.39..4.94`) | Blind / internal | M5 clearance (5.3–5.5 mm) (`STD`) | `STL` |
| `F3` | Circular hole/bore | `Z` | X=`18.50`, Y=`-0.00` | Ø`5.21` mm | `1.60` (`0.39..1.99`) | Blind / internal | M5 clearance (5.3–5.5 mm) (`STD`) | `STL` |

### 5.2 Partial Cylindrical Cradles, Rod Seats & Large Fillets

| ID | Surface | Axis | Center (mm) | Measured Ø (R) | Axial Span (mm) | Coverage | Fit RMSE | Source |
|---|---|---|---|---|---|---|---|---|
| `C1` | Concave cradle/bore | `Z` | X=`0.00`, Y=`-0.00` | Ø`8.20` (`R=4.10`) | `7.50` (`0.50..8.00`) | `80.6°` | `0.000` | `STL` |
| `C2` | Concave cradle/bore | `Z` | X=`-0.00`, Y=`-0.00` | Ø`8.20` (`R=4.10`) | `7.50` (`0.50..8.00`) | `80.5°` | `0.000` | `STL` |
| `C3` | Concave cradle/bore | `Z` | X=`-0.00`, Y=`-0.00` | Ø`8.20` (`R=4.10`) | `7.50` (`0.50..8.00`) | `78.4°` | `0.000` | `STL` |
| `C4` | Concave cradle/bore | `Z` | X=`0.00`, Y=`-0.00` | Ø`8.20` (`R=4.10`) | `7.50` (`0.50..8.00`) | `78.4°` | `0.000` | `STL` |

### 5.3 Major Axis-Aligned Planar Faces (Walls, Flanges & Steps)

| Facing | Plane Coordinate | Area | Bounding Span (mm) | Source |
|---|---|---|---|---|
| `+X` | `X = -0.50` mm | `43.4` mm² | `X[-0.5..-0.5] Y[4.1..11.0] Z[0.5..8.0]` | `STL` |
| `+X` | `X = 3.50` mm | `36.5` mm² | `X[3.5..3.5] Y[5.0..11.0] Z[0.5..8.0]` | `STL` |
| `+X` | `X = 7.25` mm | `28.6` mm² | `X[7.2..7.2] Y[-5.0..4.5] Z[2.0..5.0]` | `STL` |
| `-X` | `X = -17.00` mm | `45.0` mm² | `X[-17.0..-17.0] Y[-5.0..5.0] Z[0.5..5.0]` | `STL` |
| `-X` | `X = 0.50` mm | `43.4` mm² | `X[0.5..0.5] Y[4.1..11.0] Z[0.5..8.0]` | `STL` |
| `-X` | `X = -3.50` mm | `36.5` mm² | `X[-3.5..-3.5] Y[5.0..11.0] Z[0.5..8.0]` | `STL` |
| `+Y` | `Y = 5.00` mm | `49.9` mm² | `X[-17.0..23.2] Y[5.0..5.0] Z[0.5..5.0]` | `STL` |
| `+Y` | `Y = 11.00` mm | `45.0` mm² | `X[-3.5..3.5] Y[11.0..11.0] Z[0.5..8.0]` | `STL` |
| `-Y` | `Y = -5.00` mm | `101.7` mm² | `X[-17.0..23.2] Y[-5.0..-5.0] Z[0.5..5.0]` | `STL` |
| `+Z` | `Z = 2.00` mm | `138.1` mm² | `X[7.2..23.2] Y[-5.0..5.0] Z[2.0..2.0]` | `STL` |
| `+Z` | `Z = 5.00` mm | `109.6` mm² | `X[-17.0..7.2] Y[-5.0..5.0] Z[5.0..5.0]` | `STL` |
| `+Z` | `Z = 8.00` mm | `93.9` mm² | `X[-6.1..6.1] Y[-6.1..11.0] Z[8.0..8.0]` | `STL` |
| `-Z` | `Z = -0.00` mm | `249.3` mm² | `X[-16.5..22.8] Y[-5.6..10.5] Z[0.0..0.0]` | `STL` |

### 5.4 Major Angled Planar Faces (Chamfers, Gussets & Ramps)

| Center (X, Y, Z mm) | Unit Normal | Angle from Z | Area | Source |
|---|---|---|---|---|
| `3.77, -4.75, 0.25` | `[0.0, -0.707, -0.707]` | `45.0°` | `23.3` mm² | `STL` |

## 6. Reference Photos

- [`references/photos/tech2c_original/left_motor.jpg`](../../references/photos/tech2c_original/left_motor.jpg)
- [`references/photos/tech2c_original/left_motor2.jpg`](../../references/photos/tech2c_original/left_motor2.jpg)

## 7. Suggested SolidCraft Modelling Order & Editable Parameters

### Modelling Order
1. Same parametric model as `Y_Shaft_Clamp` with `mount_pitch_left` and `mount_pitch_right` exposed independently!

### Recommended Editable Parameters (for Parametric Rebuild / Web Configurator)
- `y_rod_d` (`8.20 mm`)
- `ear_left` / `ear_right` (`29.75 mm` asymmetric pitch)

## 8. Critical Fits, Print Orientation & Open Questions

- **Critical fits:** Unify with `XY-006` into one parametric `Y_Shaft_Clamp.sc`.
- **Print orientation:** Flat bottom face (`Z = 0`) on bed; no supports.
- **Open questions:**
- No open issues.

## 9. Acceptance Checks (Target Rebuild vs. Source STL)

| Check | Target Value | Allowed Tolerance |
|---|---|---|
| Bounding box (`ΔX × ΔY × ΔZ`) | `40.25 × 17.10 × 8.00 mm` | `±0.05 mm` per axis |
| Volume | `1,501.5 mm³` | `±1.0%` (`1,486.5..1,516.5 mm³`) |
| Primary holes / bores | `X` (8.00, 4.75) Ø3.30, `Z` (-11.25, 0.00) Ø5.20, `Z` (18.50, -0.00) Ø5.21 | Center `±0.05 mm`, Ø `±0.05 mm` |
| Max surface deviation vs. STL | `original/tech2c/stl/Y_Shaft_Clamp_Left_Motor.stl` | **`≤ 0.10 mm`** (95th pct `≤ 0.05 mm`; excl. intentional bug-fixes like non-manifold repair) |
| Watertightness | Single closed solid | `closed = true`, `0` non-manifold edges |

*Self-test note:* Primary envelope, plane heights, bore diameters, centers, and cross-section profile are fully specified across Sections 3–5 and both embedded images. Minor decorative corner radii `< 1.5 mm` not flagged in §5.2 should be matched visually against the Top/Front/Side drawings (`images/Y_Shaft_Clamp_Left_Motor_drawing.png`) and verified by the `≤ 0.10 mm` surface-deviation check.
