# XY-011 — `Dual_bushing_holder` Design Spec

> **Status / Qty:** `0 (archived unused — X uses `4× LM8UU` in assembly)` | **Source STL:** `original/tech2c/stl/Dual_bushing_holder.stl` | **Existing `.sc` counterpart:** `archive/unused_cad/Dual_bushing_holder.sc` | **Tag baseline:** `STL` (measured by `Vernier` via `trimesh`)

---

## 1. Purpose, Location & Mating Hardware

- **Purpose:** Splits/holds two `10×12×20 mm` copper-alloy bushings (or `Igus JSM-1012-10`) inside `Ø15 mm` OD `X_Carriage_v1.2` cradles.
- **Location in printer:** Tech2C original X-carriage linear bushing sleeve.
- **Mating parts & hardware:**
- `X_Carriage_v1.2` (`Ø15.50 mm` cradle)
- `2× 10×12×20 mm` bushings
- **Inferred / unconfirmed details:** Archived in `archive/unused_cad/Dual_bushing_holder.sc`; user's printer uses `8 mm` X rods, not `10 mm`.

## 2. Source Metadata & Coordinate Frame

| Field | Value | Source |
|---|---|---|
| Source file | `original/tech2c/stl/Dual_bushing_holder.stl` | `STL` |
| SHA-256 | `50008786532404fe253f680341b18ea16f91e45b18afcbac8947f652550f638e` | `STL` |
| Licence | unknown — verify upstream Tech2C (Thingiverse 1752766) | `DIM` |
| Units | `mm` (verified vs. standard fasteners / rods / 2020) | `STD`/`STL` |
| Origin | `[0, 0, 0]` = native STL coordinate origin (bbox min `[-14.50, -7.50, 0.00]` mm) | `STL` |
| Axes | Right-handed (`+X`, `+Y`, `+Z` as stored in STL; print bed rests at `Z = 0.00 mm`) | `STL` |
| Converted-mesh `.sc` | `archive/unused_cad/Dual_bushing_holder.sc` (`0` user parameters if converted mesh) | `CAD` |

## 3. Global Mesh Properties

| Property | Measured Value | Source |
|---|---|---|
| Bounding box min (`X, Y, Z`) | `[-14.50, -7.50, 0.00] mm` | `STL` |
| Bounding box max (`X, Y, Z`) | `[14.50, 7.50, 40.00] mm` | `STL` |
| Extents (`ΔX × ΔY × ΔZ`) | **`29.00 × 15.00 × 40.00 mm`** | `STL` |
| Volume | **`2,766.2 mm³`** (`2.77 cm³`) | `STL` |
| Surface area | `4,113.2 mm²` | `STL` |
| Center of mass | `[0.46, -0.00, 20.00] mm` | `STL` |
| Triangles / vertices | `3,700` tris / `1,844` verts | `STL` |
| Shells / Euler | `1` shell(s) / Euler `-6` | `STL` |
| Watertight / non-manifold edges | **`True`** / `0` non-manifold edges | `STL` |

## 4. Dimensioned Drawings & Isometric Views

![Dimensioned Top, Front, Side and Section A-A drawing of Dual_bushing_holder](images/Dual_bushing_holder_drawing.png)

![Solid shaded dual-angle isometric views of Dual_bushing_holder](images/Dual_bushing_holder_iso.png)

## 5. Measured Features (Every Detected Loop, Cradle, Wall & Chamfer)

### 5.1 Holes, Hex Nut Traps & Slots / Pockets (Dense Orthogonal Slicing)

| ID | Type | Axis | Center (mm) | Measured Size | Depth & Span (mm) | Thru/Blind | Likely Design Intent (Tag) | Source |
|---|---|---|---|---|---|---|---|---|
| `F1` | Circular hole/bore | `Y` | X=`-11.25`, Z=`20.00` | Ø`3.30` mm | `2.01` (`-1.00..1.00`) | Blind / internal | M3 clearance (3.2–3.4 mm) (`STD`) | `STL` |
| `F2` | Circular hole/bore | `Y` | X=`11.25`, Z=`4.75` | Ø`3.30` mm | `2.01` (`-1.00..1.00`) | Blind / internal | M3 clearance (3.2–3.4 mm) (`STD`) | `STL` |
| `F3` | Circular hole/bore | `Y` | X=`11.25`, Z=`35.25` | Ø`3.30` mm | `2.01` (`-1.00..1.00`) | Blind / internal | M3 clearance (3.2–3.4 mm) (`STD`) | `STL` |
| `F4` | Circular hole/bore | `Z` | X=`-0.00`, Y=`0.00` | Ø`12.30` mm | `40.00` (`0.00..40.00`) | Through | Ø12 mm smooth rod / probe bore (+clearance) (`STD`) | `STL` |

### 5.2 Partial Cylindrical Cradles, Rod Seats & Large Fillets

| ID | Surface | Axis | Center (mm) | Measured Ø (R) | Axial Span (mm) | Coverage | Fit RMSE | Source |
|---|---|---|---|---|---|---|---|---|
| `C1` | Concave cradle/bore | `Z` | X=`-0.00`, Y=`0.00` | Ø`12.30` (`R=6.15`) | `40.00` (`0.00..40.00`) | `78.7°` | `0.000` | `STL` |
| `C2` | Concave cradle/bore | `Z` | X=`0.00`, Y=`0.00` | Ø`12.30` (`R=6.15`) | `40.00` (`0.00..40.00`) | `78.7°` | `0.000` | `STL` |
| `C3` | Concave cradle/bore | `Z` | X=`-0.00`, Y=`-0.00` | Ø`12.30` (`R=6.15`) | `40.00` (`0.00..40.00`) | `78.7°` | `0.000` | `STL` |
| `C4` | Concave cradle/bore | `Z` | X=`0.00`, Y=`-0.00` | Ø`12.30` (`R=6.15`) | `40.00` (`0.00..40.00`) | `78.7°` | `0.000` | `STL` |

### 5.3 Major Axis-Aligned Planar Faces (Walls, Flanges & Steps)

| Facing | Plane Coordinate | Area | Bounding Span (mm) | Source |
|---|---|---|---|---|
| `+X` | `X = 14.50` mm | `31.0` mm² | `X[14.5..14.5] Y[-1.0..1.0] Z[0.0..40.0]` | `STL` |
| `+X` | `X = 7.43` mm | `20.7` mm² | `X[7.4..7.4] Y[-1.0..1.0] Z[14.8..25.2]` | `STL` |
| `+X` | `X = -6.15` mm | `12.1` mm² | `X[-6.2..-6.2] Y[-0.1..0.1] Z[0.0..40.0]` | `STL` |
| `-X` | `X = 6.15` mm | `12.1` mm² | `X[6.2..6.2] Y[-0.1..0.1] Z[0.0..40.0]` | `STL` |
| `+Y` | `Y = 1.00` mm | `228.1` mm² | `X[-14.5..14.5] Y[1.0..1.0] Z[0.0..40.0]` | `STL` |
| `+Y` | `Y = 7.50` mm | `21.1` mm² | `X[-0.3..0.2] Y[7.5..7.5] Z[0.0..40.0]` | `STL` |
| `+Y` | `Y = -6.15` mm | `12.1` mm² | `X[-0.1..0.1] Y[-6.2..-6.2] Z[0.0..40.0]` | `STL` |
| `-Y` | `Y = -1.00` mm | `228.1` mm² | `X[-14.5..14.5] Y[-1.0..-1.0] Z[0.0..40.0]` | `STL` |
| `-Y` | `Y = -7.50` mm | `21.1` mm² | `X[-0.3..0.2] Y[-7.5..-7.5] Z[0.0..40.0]` | `STL` |
| `-Y` | `Y = 6.15` mm | `12.1` mm² | `X[-0.1..0.1] Y[6.2..6.2] Z[0.0..40.0]` | `STL` |
| `+Z` | `Z = 40.00` mm | `71.9` mm² | `X[-7.5..14.5] Y[-7.5..7.5] Z[40.0..40.0]` | `STL` |
| `-Z` | `Z = -0.00` mm | `71.9` mm² | `X[-7.5..14.5] Y[-7.5..7.5] Z[0.0..0.0]` | `STL` |

### 5.4 Major Angled Planar Faces (Chamfers, Gussets & Ramps)

| Center (X, Y, Z mm) | Unit Normal | Angle from Z | Area | Source |
|---|---|---|---|---|
| `-10.99, -0.00, 26.64` | `[-0.812, 0.0, 0.583]` | `54.3°` | `24.1` mm² | `STL` |
| `-10.99, -0.00, 13.36` | `[-0.812, -0.0, -0.583]` | `54.3°` | `24.1` mm² | `STL` |
| `10.97, 0.00, 28.72` | `[0.707, 0.0, -0.707]` | `45.0°` | `20.0` mm² | `STL` |
| `10.97, 0.00, 11.28` | `[0.707, 0.0, 0.707]` | `45.0°` | `20.0` mm² | `STL` |

## 6. Reference Photos

- [`references/photos/tech2c_original/X_carriage.jpg`](../../references/photos/tech2c_original/X_carriage.jpg)
- [`references/photos/tech2c_original/X_carriage_top.jpg`](../../references/photos/tech2c_original/X_carriage_top.jpg)

## 7. Suggested SolidCraft Modelling Order & Editable Parameters

### Modelling Order
1. `Ø15.00 mm` outer cylinder (`40.00 mm` long) with mounting ears (`29.0 mm` wide) + `Ø12.30 mm` inner bore.

### Recommended Editable Parameters (for Parametric Rebuild / Web Configurator)
- `od` (`15.00 mm`)
- `id` (`12.30 mm`)
- `length` (`40.00 mm`)

## 8. Critical Fits, Print Orientation & Open Questions

- **Critical fits:** Fits `X_Carriage_v1.2` `Ø15.50 mm` cradle; NOT for `8 mm` bare rod without sleeve.
- **Print orientation:** Flat side (`Z = 0`) on bed; no supports.
- **Open questions:**
- Confirm whether physical printer uses `4× LM8UU` or printed 8 mm bushings.

## 9. Acceptance Checks (Target Rebuild vs. Source STL)

| Check | Target Value | Allowed Tolerance |
|---|---|---|
| Bounding box (`ΔX × ΔY × ΔZ`) | `29.00 × 15.00 × 40.00 mm` | `±0.05 mm` per axis |
| Volume | `2,766.2 mm³` | `±1.0%` (`2,738.5..2,793.9 mm³`) |
| Primary holes / bores | `Y` (-11.25, 20.00) Ø3.30, `Y` (11.25, 4.75) Ø3.30, `Y` (11.25, 35.25) Ø3.30, `Z` (-0.00, 0.00) Ø12.30 | Center `±0.05 mm`, Ø `±0.05 mm` |
| Max surface deviation vs. STL | `original/tech2c/stl/Dual_bushing_holder.stl` | **`≤ 0.10 mm`** (95th pct `≤ 0.05 mm`; excl. intentional bug-fixes like non-manifold repair) |
| Watertightness | Single closed solid | `closed = true`, `0` non-manifold edges |

*Self-test note:* Primary envelope, plane heights, bore diameters, centers, and cross-section profile are fully specified across Sections 3–5 and both embedded images. Minor decorative corner radii `< 1.5 mm` not flagged in §5.2 should be matched visually against the Top/Front/Side drawings (`images/Dual_bushing_holder_drawing.png`) and verified by the `≤ 0.10 mm` surface-deviation check.
