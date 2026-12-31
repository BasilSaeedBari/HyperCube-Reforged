# XY-006 — `Y_Shaft_Clamp` Design Spec

> **Status / Qty:** `3 (active)` | **Source STL:** `original/tech2c/stl/Y_Shaft_Clamp.stl` | **Existing `.sc` counterpart:** `cad/as_built/printed_parts/Y_Shaft_Clamp.sc` | **Tag baseline:** `STL` (measured by `Vernier` via `trimesh`)

---

## 1. Purpose, Location & Mating Hardware

- **Purpose:** Clamps the ends of the two `8 mm` Y smooth rods onto the top 2020 frame rails with an M3 pinch slit.
- **Location in printer:** Top front-right, rear-left, and rear-right 2020 Y-rail corners (front-left uses `XY-007`).
- **Mating parts & hardware:**
- `Rail_2020_Y` (`2× M5×10` + T-nuts, `22.50 mm` pitch)
- `Y rod` (`Ø8 mm`, `8.20 mm` bore)
- M3 pinch bolt + nut
- **Inferred / unconfirmed details:** Confirmed white on user's printer (`9.29.15 PM (1).jpeg`, `9.29.17 PM (2).jpeg`).

## 2. Source Metadata & Coordinate Frame

| Field | Value | Source |
|---|---|---|
| Source file | `original/tech2c/stl/Y_Shaft_Clamp.stl` | `STL` |
| SHA-256 | `c7f68284f49c614d1e2696accd806847b10590c6fb95b31bf6bc72a017c00d3b` | `STL` |
| Licence | unknown — verify upstream Tech2C (Thingiverse 1752766) | `DIM` |
| Units | `mm` (verified vs. standard fasteners / rods / 2020) | `STD`/`STL` |
| Origin | `[0, 0, 0]` = native STL coordinate origin (bbox min `[-17.00, -6.10, 0.00]` mm) | `STL` |
| Axes | Right-handed (`+X`, `+Y`, `+Z` as stored in STL; print bed rests at `Z = 0.00 mm`) | `STL` |
| Converted-mesh `.sc` | `cad/as_built/printed_parts/Y_Shaft_Clamp.sc` (`0` user parameters if converted mesh) | `CAD` |

## 3. Global Mesh Properties

| Property | Measured Value | Source |
|---|---|---|
| Bounding box min (`X, Y, Z`) | `[-17.00, -6.10, 0.00] mm` | `STL` |
| Bounding box max (`X, Y, Z`) | `[17.00, 11.00, 8.00] mm` | `STL` |
| Extents (`ΔX × ΔY × ΔZ`) | **`34.00 × 17.10 × 8.00 mm`** | `STL` |
| Volume | **`1,604.8 mm³`** (`1.60 cm³`) | `STL` |
| Surface area | `1,656.5 mm²` | `STL` |
| Center of mass | `[0.00, 0.92, 3.16] mm` | `STL` |
| Triangles / vertices | `5,012` tris / `2,500` verts | `STL` |
| Shells / Euler | `1` shell(s) / Euler `-6` | `STL` |
| Watertight / non-manifold edges | **`True`** / `0` non-manifold edges | `STL` |

## 4. Dimensioned Drawings & Isometric Views

![Dimensioned Top, Front, Side and Section A-A drawing of Y_Shaft_Clamp](images/Y_Shaft_Clamp_drawing.png)

![Solid shaded dual-angle isometric views of Y_Shaft_Clamp](images/Y_Shaft_Clamp_iso.png)

## 5. Measured Features (Every Detected Loop, Cradle, Wall & Chamfer)

### 5.1 Holes, Hex Nut Traps & Slots / Pockets (Dense Orthogonal Slicing)

| ID | Type | Axis | Center (mm) | Measured Size | Depth & Span (mm) | Thru/Blind | Likely Design Intent (Tag) | Source |
|---|---|---|---|---|---|---|---|---|
| `F1` | Circular hole/bore | `X` | Y=`8.00`, Z=`4.75` | Ø`3.30` mm | `3.00` (`-3.50..-0.50`) | Blind / internal | M3 clearance (3.2–3.4 mm) (`STD`) | `STL` |
| `F2` | Circular hole/bore | `Z` | X=`-11.25`, Y=`0.00` | Ø`5.20` mm | `4.55` (`0.39..4.94`) | Blind / internal | M5 clearance (5.3–5.5 mm) (`STD`) | `STL` |
| `F3` | Circular hole/bore | `Z` | X=`11.25`, Y=`-0.00` | Ø`5.20` mm | `4.55` (`0.39..4.94`) | Blind / internal | M5 clearance (5.3–5.5 mm) (`STD`) | `STL` |

### 5.2 Partial Cylindrical Cradles, Rod Seats & Large Fillets

| ID | Surface | Axis | Center (mm) | Measured Ø (R) | Axial Span (mm) | Coverage | Fit RMSE | Source |
|---|---|---|---|---|---|---|---|---|
| `C1` | Concave cradle/bore | `Z` | X=`-0.00`, Y=`-0.00` | Ø`8.20` (`R=4.10`) | `7.50` (`0.50..8.00`) | `80.5°` | `0.000` | `STL` |
| `C2` | Concave cradle/bore | `Z` | X=`0.00`, Y=`-0.00` | Ø`8.20` (`R=4.10`) | `7.50` (`0.50..8.00`) | `80.6°` | `0.000` | `STL` |
| `C3` | Concave cradle/bore | `Z` | X=`-0.00`, Y=`-0.00` | Ø`8.20` (`R=4.10`) | `7.50` (`0.50..8.00`) | `78.4°` | `0.000` | `STL` |
| `C4` | Concave cradle/bore | `Z` | X=`0.00`, Y=`-0.00` | Ø`8.20` (`R=4.10`) | `7.50` (`0.50..8.00`) | `78.4°` | `0.000` | `STL` |

### 5.3 Major Axis-Aligned Planar Faces (Walls, Flanges & Steps)

| Facing | Plane Coordinate | Area | Bounding Span (mm) | Source |
|---|---|---|---|---|
| `+X` | `X = 17.00` mm | `45.0` mm² | `X[17.0..17.0] Y[-5.0..5.0] Z[0.5..5.0]` | `STL` |
| `+X` | `X = -0.50` mm | `43.4` mm² | `X[-0.5..-0.5] Y[4.1..11.0] Z[0.5..8.0]` | `STL` |
| `+X` | `X = 3.50` mm | `36.5` mm² | `X[3.5..3.5] Y[5.0..11.0] Z[0.5..8.0]` | `STL` |
| `-X` | `X = -17.00` mm | `45.0` mm² | `X[-17.0..-17.0] Y[-5.0..5.0] Z[0.5..5.0]` | `STL` |
| `-X` | `X = 0.50` mm | `43.4` mm² | `X[0.5..0.5] Y[4.1..11.0] Z[0.5..8.0]` | `STL` |
| `-X` | `X = -3.50` mm | `36.5` mm² | `X[-3.5..-3.5] Y[5.0..11.0] Z[0.5..8.0]` | `STL` |
| `+Y` | `Y = 5.00` mm | `60.8` mm² | `X[-17.0..17.0] Y[5.0..5.0] Z[0.5..5.0]` | `STL` |
| `+Y` | `Y = 11.00` mm | `45.0` mm² | `X[-3.5..3.5] Y[11.0..11.0] Z[0.5..8.0]` | `STL` |
| `-Y` | `Y = -5.00` mm | `121.6` mm² | `X[-17.0..17.0] Y[-5.0..-5.0] Z[0.5..5.0]` | `STL` |
| `+Z` | `Z = 5.00` mm | `185.2` mm² | `X[-17.0..17.0] Y[-5.0..5.0] Z[5.0..5.0]` | `STL` |
| `+Z` | `Z = 8.00` mm | `93.9` mm² | `X[-6.1..6.1] Y[-6.1..11.0] Z[8.0..8.0]` | `STL` |
| `-Z` | `Z = -0.00` mm | `193.1` mm² | `X[-16.5..16.5] Y[-5.6..10.5] Z[0.0..0.0]` | `STL` |

### 5.4 Major Angled Planar Faces (Chamfers, Gussets & Ramps)

| Center (X, Y, Z mm) | Unit Normal | Angle from Z | Area | Source |
|---|---|---|---|---|
| `0.00, -4.75, 0.25` | `[0.0, -0.707, -0.707]` | `45.0°` | `18.9` mm² | `STL` |

## 6. Reference Photos

- [`references/photos/my_printer/WhatsApp Image 2026-12-29 at 9.29.15 PM (1).jpeg`](../../references/photos/my_printer/WhatsApp%20Image%202026-12-29%20at%209.29.15%20PM%20%281%29.jpeg)
- [`references/photos/my_printer/WhatsApp Image 2026-12-29 at 9.29.17 PM (2).jpeg`](../../references/photos/my_printer/WhatsApp%20Image%202026-12-29%20at%209.29.17%20PM%20%282%29.jpeg)
- [`references/photos/tech2c_original/XY_idler_left.jpg`](../../references/photos/tech2c_original/XY_idler_left.jpg)

## 7. Suggested SolidCraft Modelling Order & Editable Parameters

### Modelling Order
1. Low-profile clamp body (`34.0 × 17.1 × 8.0 mm`) extruded along `Z` with `Ø8.20 mm` vertical rod bore, radial pinch slit, `2× M5` mounting holes (`22.50 mm` pitch), and cross-axis M3 pinch bolt hole + nut pocket.

### Recommended Editable Parameters (for Parametric Rebuild / Web Configurator)
- `y_rod_d` (`8.20 mm` w/ clearance)
- `mount_pitch` (`22.50 mm`)
- `clamp_h` (`8.00 mm`)

## 8. Critical Fits, Print Orientation & Open Questions

- **Critical fits:** Slit + pinch screw grips `8.0 mm` hardened rod cleanly.
- **Print orientation:** Flat bottom face (`Z = 0`) on bed; no supports.
- **Open questions:**
- Verify rod center height above top 2020 face matches `y_rod_z = frame_h - 68 mm`.

## 9. Acceptance Checks (Target Rebuild vs. Source STL)

| Check | Target Value | Allowed Tolerance |
|---|---|---|
| Bounding box (`ΔX × ΔY × ΔZ`) | `34.00 × 17.10 × 8.00 mm` | `±0.05 mm` per axis |
| Volume | `1,604.8 mm³` | `±1.0%` (`1,588.8..1,620.8 mm³`) |
| Primary holes / bores | `X` (8.00, 4.75) Ø3.30, `Z` (-11.25, 0.00) Ø5.20, `Z` (11.25, -0.00) Ø5.20 | Center `±0.05 mm`, Ø `±0.05 mm` |
| Max surface deviation vs. STL | `original/tech2c/stl/Y_Shaft_Clamp.stl` | **`≤ 0.10 mm`** (95th pct `≤ 0.05 mm`; excl. intentional bug-fixes like non-manifold repair) |
| Watertightness | Single closed solid | `closed = true`, `0` non-manifold edges |

*Self-test note:* Primary envelope, plane heights, bore diameters, centers, and cross-section profile are fully specified across Sections 3–5 and both embedded images. Minor decorative corner radii `< 1.5 mm` not flagged in §5.2 should be matched visually against the Top/Front/Side drawings (`images/Y_Shaft_Clamp_drawing.png`) and verified by the `≤ 0.10 mm` surface-deviation check.
