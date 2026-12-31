# Z-008 — `Z_EndStop_Adjust_v1.1` Design Spec

> **Status / Qty:** `0 (optional / not installed, mesh-only)` | **Source STL:** `original/tech2c/stl/Z_EndStop_Adjust_v1.1.stl` | **Existing `.sc` counterpart:** `*(none — mesh-only)*` | **Tag baseline:** `STL` (measured by `Vernier` via `trimesh`)

---

## 1. Purpose, Location & Mating Hardware

- **Purpose:** 2020-mounted block holding an adjustable `M3` trigger screw to depress the Z-endstop switch cleanly.
- **Location in printer:** Top of bed carriage side rail / beside Z smooth rod.
- **Mating parts & hardware:**
- `BED-RAILS` (`1× M5`)
- `M3×25` adjust screw + nut
- **Inferred / unconfirmed details:** Physical printer triggers `Z_Endstop_Holder_APPROX` directly off the top face of `Z_Carriage_v1.1`.

## 2. Source Metadata & Coordinate Frame

| Field | Value | Source |
|---|---|---|
| Source file | `original/tech2c/stl/Z_EndStop_Adjust_v1.1.stl` | `STL` |
| SHA-256 | `7bc9634f29fb48b38873fcb2d8feac0ccec381273bb7237ed9a5d25506ffaac5` | `STL` |
| Licence | unknown — verify upstream Tech2C (Thingiverse 1752766) | `DIM` |
| Units | `mm` (verified vs. standard fasteners / rods / 2020) | `STD`/`STL` |
| Origin | `[0, 0, 0]` = native STL coordinate origin (bbox min `[-7.75, -18.25, 0.00]` mm) | `STL` |
| Axes | Right-handed (`+X`, `+Y`, `+Z` as stored in STL; print bed rests at `Z = 0.00 mm`) | `STL` |
| Converted-mesh `.sc` | `*(none — mesh-only)*` (`0` user parameters if converted mesh) | `CAD` |

## 3. Global Mesh Properties

| Property | Measured Value | Source |
|---|---|---|
| Bounding box min (`X, Y, Z`) | `[-7.75, -18.25, 0.00] mm` | `STL` |
| Bounding box max (`X, Y, Z`) | `[12.25, 4.75, 20.00] mm` | `STL` |
| Extents (`ΔX × ΔY × ΔZ`) | **`20.00 × 23.00 × 20.00 mm`** | `STL` |
| Volume | **`3,642.0 mm³`** (`3.64 cm³`) | `STL` |
| Surface area | `2,147.3 mm²` | `STL` |
| Center of mass | `[1.50, -7.67, 10.29] mm` | `STL` |
| Triangles / vertices | `1,632` tris / `812` verts | `STL` |
| Shells / Euler | `1` shell(s) / Euler `-4` | `STL` |
| Watertight / non-manifold edges | **`True`** / `0` non-manifold edges | `STL` |

## 4. Dimensioned Drawings & Isometric Views

![Dimensioned Top, Front, Side and Section A-A drawing of Z_EndStop_Adjust_v1.1](images/Z_EndStop_Adjust_v1.1_drawing.png)

![Solid shaded dual-angle isometric views of Z_EndStop_Adjust_v1.1](images/Z_EndStop_Adjust_v1.1_iso.png)

## 5. Measured Features (Every Detected Loop, Cradle, Wall & Chamfer)

### 5.1 Holes, Hex Nut Traps & Slots / Pockets (Dense Orthogonal Slicing)

| ID | Type | Axis | Center (mm) | Measured Size | Depth & Span (mm) | Thru/Blind | Likely Design Intent (Tag) | Source |
|---|---|---|---|---|---|---|---|---|
| `F1` | Circular hole/bore | `X` | Y=`-15.25`, Z=`12.50` | Ø`3.00` mm | `2.76` (`4.26..7.01`) | Blind / internal | M3 self-tap / snug clearance (`EST`) | `STL` |
| `F2` | Circular hole/bore | `X` | Y=`-0.25`, Z=`10.00` | Ø`5.30` mm | `4.99` (`-7.75..-2.76`) | Blind / internal | M5 clearance (5.3–5.5 mm) (`STD`) | `STL` |
| `F3` | Slot / pocket / inner loop | `Y` | X=`8.25`, Z=`12.50` | `2.50 × 5.75` mm | `1.48` (`-18.25..-16.77`) | Blind / internal | Verify mating feature (`UNKNOWN`) | `STL` |

### 5.2 Partial Cylindrical Cradles, Rod Seats & Large Fillets

| ID | Surface | Axis | Center (mm) | Measured Ø (R) | Axial Span (mm) | Coverage | Fit RMSE | Source |
|---|---|---|---|---|---|---|---|---|
| — | *(None detected above threshold ≥ 60° concave / ≥ 90° convex)* | — | — | — | — | — | — | `STL` |

### 5.3 Major Axis-Aligned Planar Faces (Walls, Flanges & Steps)

| Facing | Plane Coordinate | Area | Bounding Span (mm) | Source |
|---|---|---|---|---|
| `+X` | `X = -2.75` mm | `177.9` mm² | `X[-2.8..-2.8] Y[-5.2..4.8] Z[0.0..20.0]` | `STL` |
| `+X` | `X = 12.25` mm | `132.9` mm² | `X[12.2..12.2] Y[-18.2..-10.2] Z[0.0..20.0]` | `STL` |
| `+X` | `X = 7.00` mm | `24.5` mm² | `X[7.0..7.0] Y[-18.2..-11.9] Z[9.6..15.4]` | `STL` |
| `-X` | `X = -7.75` mm | `277.9` mm² | `X[-7.8..-7.8] Y[-10.2..4.8] Z[0.0..20.0]` | `STL` |
| `-X` | `X = 4.25` mm | `132.9` mm² | `X[4.2..4.2] Y[-18.2..-10.2] Z[0.0..20.0]` | `STL` |
| `-X` | `X = 9.50` mm | `24.5` mm² | `X[9.5..9.5] Y[-18.2..-11.9] Z[9.6..15.4]` | `STL` |
| `+Y` | `Y = -5.25` mm | `200.0` mm² | `X[-2.8..7.2] Y[-5.2..-5.2] Z[0.0..20.0]` | `STL` |
| `+Y` | `Y = 4.75` mm | `100.0` mm² | `X[-7.8..-2.8] Y[4.8..4.8] Z[0.0..20.0]` | `STL` |
| `-Y` | `Y = -10.25` mm | `240.0` mm² | `X[-7.8..4.2] Y[-10.2..-10.2] Z[0.0..20.0]` | `STL` |
| `-Y` | `Y = -18.25` mm | `105.6` mm² | `X[4.2..12.2] Y[-18.2..-18.2] Z[5.0..20.0]` | `STL` |
| `+Z` | `Z = 20.00` mm | `201.5` mm² | `X[-7.8..12.2] Y[-18.2..4.8] Z[20.0..20.0]` | `STL` |
| `+Z` | `Z = 9.62` mm | `11.6` mm² | `X[7.0..9.5] Y[-18.2..-13.6] Z[9.6..9.6]` | `STL` |
| `-Z` | `Z = -0.00` mm | `137.5` mm² | `X[-7.8..12.2] Y[-10.2..4.8] Z[0.0..0.0]` | `STL` |
| `-Z` | `Z = 15.38` mm | `11.6` mm² | `X[7.0..9.5] Y[-18.2..-13.6] Z[15.4..15.4]` | `STL` |

### 5.4 Major Angled Planar Faces (Chamfers, Gussets & Ramps)

| Center (X, Y, Z mm) | Unit Normal | Angle from Z | Area | Source |
|---|---|---|---|---|
| `9.75, -7.75, 10.00` | `[0.707, 0.707, 0.0]` | `90.0°` | `141.4` mm² | `STL` |
| `8.25, -14.25, 2.50` | `[0.0, -0.53, -0.848]` | `32.0°` | `75.5` mm² | `STL` |

## 6. Reference Photos

- [`references/photos/tech2c_original/Z_motor.jpg`](../../references/photos/tech2c_original/Z_motor.jpg)

## 7. Suggested SolidCraft Modelling Order & Editable Parameters

### Modelling Order
1. L-block (`20.0 × 23.0 × 20.0 mm`) with `1× M5` T-slot hole and perpendicular `1× M3` adjusting screw hole.

### Recommended Editable Parameters (for Parametric Rebuild / Web Configurator)
- `block_w` (`20.0 mm`)
- `adjust_hole_d` (`3.0–3.3 mm`)

## 8. Critical Fits, Print Orientation & Open Questions

- **Critical fits:** Optional; not needed if triggering directly off `Z_Carriage` top.
- **Print orientation:** Flat on bed.
- **Open questions:**
- Confirm whether user wants an adjustable M3 trigger screw when moving to `Redesigned_Z_Bushing`.

## 9. Acceptance Checks (Target Rebuild vs. Source STL)

| Check | Target Value | Allowed Tolerance |
|---|---|---|
| Bounding box (`ΔX × ΔY × ΔZ`) | `20.00 × 23.00 × 20.00 mm` | `±0.05 mm` per axis |
| Volume | `3,642.0 mm³` | `±1.0%` (`3,605.6..3,678.4 mm³`) |
| Primary holes / bores | `X` (-15.25, 12.50) Ø3.00, `X` (-0.25, 10.00) Ø5.30 | Center `±0.05 mm`, Ø `±0.05 mm` |
| Max surface deviation vs. STL | `original/tech2c/stl/Z_EndStop_Adjust_v1.1.stl` | **`≤ 0.10 mm`** (95th pct `≤ 0.05 mm`; excl. intentional bug-fixes like non-manifold repair) |
| Watertightness | Single closed solid | `closed = true`, `0` non-manifold edges |

*Self-test note:* Primary envelope, plane heights, bore diameters, centers, and cross-section profile are fully specified across Sections 3–5 and both embedded images. Minor decorative corner radii `< 1.5 mm` not flagged in §5.2 should be matched visually against the Top/Front/Side drawings (`images/Z_EndStop_Adjust_v1.1_drawing.png`) and verified by the `≤ 0.10 mm` surface-deviation check.
