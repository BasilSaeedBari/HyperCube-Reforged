# HE-008 — `Spool_Axle_Clamp` Design Spec

> **Status / Qty:** `0 (optional / not installed, mesh-only)` | **Source STL:** `original/tech2c/stl/Spool_Axle_Clamp.stl` | **Existing `.sc` counterpart:** `*(none — mesh-only)*` | **Tag baseline:** `STL` (measured by `Vernier` via `trimesh`)

---

## 1. Purpose, Location & Mating Hardware

- **Purpose:** Clamps an `M8` threaded rod spool axle (`8.20 mm` bore) to a 2020 extrusion.
- **Location in printer:** 2020 frame rail (Tech2C original spool holder).
- **Mating parts & hardware:**
- `FRM-2020` (`2× M5`)
- `M8` threaded rod (`8.20 mm` bore)
- **Inferred / unconfirmed details:** Not visible in user's `my_printer` photos.

## 2. Source Metadata & Coordinate Frame

| Field | Value | Source |
|---|---|---|
| Source file | `original/tech2c/stl/Spool_Axle_Clamp.stl` | `STL` |
| SHA-256 | `21c8f8b358152613b08c7096f11dca205900bb27c971f5938067bf871523ad4c` | `STL` |
| Licence | unknown — verify upstream Tech2C (Thingiverse 1752766) | `DIM` |
| Units | `mm` (verified vs. standard fasteners / rods / 2020) | `STD`/`STL` |
| Origin | `[0, 0, 0]` = native STL coordinate origin (bbox min `[-10.00, -20.00, 0.00]` mm) | `STL` |
| Axes | Right-handed (`+X`, `+Y`, `+Z` as stored in STL; print bed rests at `Z = 0.00 mm`) | `STL` |
| Converted-mesh `.sc` | `*(none — mesh-only)*` (`0` user parameters if converted mesh) | `CAD` |

## 3. Global Mesh Properties

| Property | Measured Value | Source |
|---|---|---|
| Bounding box min (`X, Y, Z`) | `[-10.00, -20.00, 0.00] mm` | `STL` |
| Bounding box max (`X, Y, Z`) | `[10.00, 20.00, 17.94] mm` | `STL` |
| Extents (`ΔX × ΔY × ΔZ`) | **`20.00 × 40.00 × 17.94 mm`** | `STL` |
| Volume | **`6,078.5 mm³`** (`6.08 cm³`) | `STL` |
| Surface area | `3,681.8 mm²` | `STL` |
| Center of mass | `[0.00, 0.00, 5.60] mm` | `STL` |
| Triangles / vertices | `6,298` tris / `3,139` verts | `STL` |
| Shells / Euler | `1` shell(s) / Euler `-10` | `STL` |
| Watertight / non-manifold edges | **`True`** / `0` non-manifold edges | `STL` |

## 4. Dimensioned Drawings & Isometric Views

![Dimensioned Top, Front, Side and Section A-A drawing of Spool_Axle_Clamp](images/Spool_Axle_Clamp_drawing.png)

![Solid shaded dual-angle isometric views of Spool_Axle_Clamp](images/Spool_Axle_Clamp_iso.png)

## 5. Measured Features (Every Detected Loop, Cradle, Wall & Chamfer)

### 5.1 Holes, Hex Nut Traps & Slots / Pockets (Dense Orthogonal Slicing)

| ID | Type | Axis | Center (mm) | Measured Size | Depth & Span (mm) | Thru/Blind | Likely Design Intent (Tag) | Source |
|---|---|---|---|---|---|---|---|---|
| `F1` | Circular hole/bore | `Y` | X=`-5.00`, Z=`15.50` | Ø`3.00` mm | `3.00` (`-4.00..-1.00`) | Blind / internal | M3 self-tap / snug clearance (`EST`) | `STL` |
| `F2` | Circular hole/bore | `Y` | X=`5.00`, Z=`15.50` | Ø`3.00` mm | `3.00` (`-4.00..-1.00`) | Blind / internal | M3 self-tap / snug clearance (`EST`) | `STL` |
| `F3` | Circular hole/bore | `Z` | X=`0.00`, Y=`-14.50` | Ø`5.30` mm | `4.56` (`0.48..5.04`) | Blind / internal | M5 clearance (5.3–5.5 mm) (`STD`) | `STL` |
| `F4` | Circular hole/bore | `Z` | X=`-0.00`, Y=`14.50` | Ø`5.30` mm | `4.56` (`0.48..5.04`) | Blind / internal | M5 clearance (5.3–5.5 mm) (`STD`) | `STL` |

### 5.2 Partial Cylindrical Cradles, Rod Seats & Large Fillets

| ID | Surface | Axis | Center (mm) | Measured Ø (R) | Axial Span (mm) | Coverage | Fit RMSE | Source |
|---|---|---|---|---|---|---|---|---|
| `C1` | Concave cradle/bore | `X` | Y=`-0.00`, Z=`9.00` | Ø`8.20` (`R=4.10`) | `20.00` (`-10.00..10.00`) | `79.1°` | `0.000` | `STL` |
| `C2` | Concave cradle/bore | `X` | Y=`0.00`, Z=`9.00` | Ø`8.20` (`R=4.10`) | `20.00` (`-10.00..10.00`) | `79.1°` | `0.000` | `STL` |
| `C3` | Concave cradle/bore | `X` | Y=`0.00`, Z=`9.00` | Ø`8.20` (`R=4.10`) | `20.00` (`-10.00..10.00`) | `71.3°` | `0.000` | `STL` |
| `C4` | Concave cradle/bore | `X` | Y=`-0.00`, Z=`9.00` | Ø`8.20` (`R=4.10`) | `20.00` (`-10.00..10.00`) | `71.3°` | `0.000` | `STL` |

### 5.3 Major Axis-Aligned Planar Faces (Walls, Flanges & Steps)

| Facing | Plane Coordinate | Area | Bounding Span (mm) | Source |
|---|---|---|---|---|
| `+X` | `X = 10.00` mm | `290.7` mm² | `X[10.0..10.0] Y[-17.1..17.1] Z[0.5..17.9]` | `STL` |
| `+X` | `X = -8.00` mm | `24.3` mm² | `X[-8.0..-8.0] Y[-8.3..8.3] Z[12.5..17.1]` | `STL` |
| `+X` | `X = 2.00` mm | `24.3` mm² | `X[2.0..2.0] Y[-8.3..8.3] Z[12.5..17.1]` | `STL` |
| `-X` | `X = -10.00` mm | `290.7` mm² | `X[-10.0..-10.0] Y[-17.1..17.1] Z[0.5..17.9]` | `STL` |
| `-X` | `X = 8.00` mm | `24.3` mm² | `X[8.0..8.0] Y[-8.3..8.3] Z[12.5..17.1]` | `STL` |
| `-X` | `X = -2.00` mm | `24.3` mm² | `X[-2.0..-2.0] Y[-8.3..8.3] Z[12.5..17.1]` | `STL` |
| `+Y` | `Y = -1.00` mm | `85.2` mm² | `X[-10.0..10.0] Y[-1.0..-1.0] Z[13.0..17.9]` | `STL` |
| `+Y` | `Y = 9.00` mm | `84.1` mm² | `X[-10.0..10.0] Y[9.0..9.0] Z[5.0..9.2]` | `STL` |
| `+Y` | `Y = 20.00` mm | `64.2` mm² | `X[-7.2..7.2] Y[20.0..20.0] Z[0.5..5.0]` | `STL` |
| `-Y` | `Y = 1.00` mm | `85.2` mm² | `X[-10.0..10.0] Y[1.0..1.0] Z[13.0..17.9]` | `STL` |
| `-Y` | `Y = -9.00` mm | `84.1` mm² | `X[-10.0..10.0] Y[-9.0..-9.0] Z[5.0..9.2]` | `STL` |
| `-Y` | `Y = -20.00` mm | `64.2` mm² | `X[-7.2..7.2] Y[-20.0..-20.0] Z[0.5..5.0]` | `STL` |
| `+Z` | `Z = 5.00` mm | `388.2` mm² | `X[-10.0..10.0] Y[-20.0..20.0] Z[5.0..5.0]` | `STL` |
| `+Z` | `Z = 12.50` mm | `103.0` mm² | `X[-8.0..8.0] Y[-8.3..8.3] Z[12.5..12.5]` | `STL` |
| `-Z` | `Z = -0.00` mm | `677.4` mm² | `X[-9.5..9.5] Y[-19.5..19.5] Z[0.0..0.0]` | `STL` |

### 5.4 Major Angled Planar Faces (Chamfers, Gussets & Ramps)

| Center (X, Y, Z mm) | Unit Normal | Angle from Z | Area | Source |
|---|---|---|---|---|
| `9.75, 0.00, 0.25` | `[0.707, 0.0, -0.707]` | `45.0°` | `25.6` mm² | `STL` |
| `-9.75, 0.00, 0.25` | `[-0.707, -0.0, -0.707]` | `45.0°` | `25.6` mm² | `STL` |

## 6. Reference Photos

- [`references/photos/tech2c_original/Spool_holder.jpg`](../../references/photos/tech2c_original/Spool_holder.jpg)

## 7. Suggested SolidCraft Modelling Order & Editable Parameters

### Modelling Order
1. Flat 2020 base (`20.0 × 40.0 mm`) with `2× M5` holes + side boss carrying `Ø8.20 mm` axle bore with split pinch clamp.

### Recommended Editable Parameters (for Parametric Rebuild / Web Configurator)
- `axle_d` (`8.20 mm`)
- `mount_pitch` (`~25–28 mm`)

## 8. Critical Fits, Print Orientation & Open Questions

- **Critical fits:** Pinch clearance on `M8` rod.
- **Print orientation:** Side face flat on bed.
- **Open questions:**
- Confirm if needed in web configurator.

## 9. Acceptance Checks (Target Rebuild vs. Source STL)

| Check | Target Value | Allowed Tolerance |
|---|---|---|
| Bounding box (`ΔX × ΔY × ΔZ`) | `20.00 × 40.00 × 17.94 mm` | `±0.05 mm` per axis |
| Volume | `6,078.5 mm³` | `±1.0%` (`6,017.7..6,139.3 mm³`) |
| Primary holes / bores | `Y` (-5.00, 15.50) Ø3.00, `Y` (5.00, 15.50) Ø3.00, `Z` (0.00, -14.50) Ø5.30, `Z` (-0.00, 14.50) Ø5.30 | Center `±0.05 mm`, Ø `±0.05 mm` |
| Max surface deviation vs. STL | `original/tech2c/stl/Spool_Axle_Clamp.stl` | **`≤ 0.10 mm`** (95th pct `≤ 0.05 mm`; excl. intentional bug-fixes like non-manifold repair) |
| Watertightness | Single closed solid | `closed = true`, `0` non-manifold edges |

*Self-test note:* Primary envelope, plane heights, bore diameters, centers, and cross-section profile are fully specified across Sections 3–5 and both embedded images. Minor decorative corner radii `< 1.5 mm` not flagged in §5.2 should be matched visually against the Top/Front/Side drawings (`images/Spool_Axle_Clamp_drawing.png`) and verified by the `≤ 0.10 mm` surface-deviation check.
