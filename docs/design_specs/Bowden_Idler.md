# HE-006 — `Bowden_Idler` Design Spec

> **Status / Qty:** `0 (legacy superseded, mesh-only)` | **Source STL:** `original/tech2c/stl/Bowden_Idler.stl` | **Existing `.sc` counterpart:** `*(none — mesh-only)*` | **Tag baseline:** `STL` (measured by `Vernier` via `trimesh`)

---

## 1. Purpose, Location & Mating Hardware

- **Purpose:** Pivoting idler arm carrying a `608`/`625` bearing pressing filament against the drive gear.
- **Location in printer:** Companion tension arm for `Bowden_Motor_v1.1`.
- **Mating parts & hardware:**
- `Bowden_Motor_v1.1`
- Bearing + spring + M3
- **Inferred / unconfirmed details:** Legacy reference only; user uses metal MK8 extruder.

## 2. Source Metadata & Coordinate Frame

| Field | Value | Source |
|---|---|---|
| Source file | `original/tech2c/stl/Bowden_Idler.stl` | `STL` |
| SHA-256 | `f497a851e6f95661b2941ac381ed93754502bde5ad118e7c9ef37abe10d16f0c` | `STL` |
| Licence | unknown — verify upstream Tech2C (Thingiverse 1752766) | `DIM` |
| Units | `mm` (verified vs. standard fasteners / rods / 2020) | `STD`/`STL` |
| Origin | `[0, 0, 0]` = native STL coordinate origin (bbox min `[54.26, 32.31, 0.00]` mm) | `STL` |
| Axes | Right-handed (`+X`, `+Y`, `+Z` as stored in STL; print bed rests at `Z = 0.00 mm`) | `STL` |
| Converted-mesh `.sc` | `*(none — mesh-only)*` (`0` user parameters if converted mesh) | `CAD` |

## 3. Global Mesh Properties

| Property | Measured Value | Source |
|---|---|---|
| Bounding box min (`X, Y, Z`) | `[54.26, 32.31, 0.00] mm` | `STL` |
| Bounding box max (`X, Y, Z`) | `[66.86, 71.56, 14.99] mm` | `STL` |
| Extents (`ΔX × ΔY × ΔZ`) | **`12.60 × 39.25 × 14.99 mm`** | `STL` |
| Volume | **`2,291.4 mm³`** (`2.29 cm³`) | `STL` |
| Surface area | `1,992.4 mm²` | `STL` |
| Center of mass | `[60.04, 54.44, 4.14] mm` | `STL` |
| Triangles / vertices | `1,944` tris / `964` verts | `STL` |
| Shells / Euler | `1` shell(s) / Euler `-8` | `STL` |
| Watertight / non-manifold edges | **`True`** / `0` non-manifold edges | `STL` |

## 4. Dimensioned Drawings & Isometric Views

![Dimensioned Top, Front, Side and Section A-A drawing of Bowden_Idler](images/Bowden_Idler_drawing.png)

![Solid shaded dual-angle isometric views of Bowden_Idler](images/Bowden_Idler_iso.png)

## 5. Measured Features (Every Detected Loop, Cradle, Wall & Chamfer)

### 5.1 Holes, Hex Nut Traps & Slots / Pockets (Dense Orthogonal Slicing)

| ID | Type | Axis | Center (mm) | Measured Size | Depth & Span (mm) | Thru/Blind | Likely Design Intent (Tag) | Source |
|---|---|---|---|---|---|---|---|---|
| `F1` | Circular hole/bore | `X` | Y=`50.56`, Z=`11.00` | Ø`2.75` mm | `2.30` (`54.26..56.55`) | Blind / internal | Verify mating feature (`UNKNOWN`) | `STL` |
| `F2` | Circular hole/bore | `X` | Y=`66.06`, Z=`5.50` | Ø`3.30` mm | `4.82` (`54.26..59.08`) | Blind / internal | M3 clearance (3.2–3.4 mm) (`STD`) | `STL` |
| `F3` | Slot / pocket / inner loop | `Z` | X=`59.36`, Y=`39.94` | `3.31 × 4.81` mm | `2.01` (`0.23..2.23`) | Blind / internal | M3 clearance (3.2–3.4 mm) (`STD`) | `STL` |

### 5.2 Partial Cylindrical Cradles, Rod Seats & Large Fillets

| ID | Surface | Axis | Center (mm) | Measured Ø (R) | Axial Span (mm) | Coverage | Fit RMSE | Source |
|---|---|---|---|---|---|---|---|---|
| `C1` | Concave cradle/bore | `X` | Y=`50.54`, Z=`11.04` | Ø`15.52` (`R=7.76`) | `12.60` (`54.26..66.86`) | `61.6°` | `0.025` | `STL` |

### 5.3 Major Axis-Aligned Planar Faces (Walls, Flanges & Steps)

| Facing | Plane Coordinate | Area | Bounding Span (mm) | Source |
|---|---|---|---|---|
| `+X` | `X = 66.86` mm | `118.7` mm² | `X[66.9..66.9] Y[32.3..67.4] Z[0.4..9.2]` | `STL` |
| `+X` | `X = 64.26` mm | `78.0` mm² | `X[64.3..64.3] Y[46.6..54.6] Z[3.3..15.0]` | `STL` |
| `+X` | `X = 56.46` mm | `67.7` mm² | `X[56.5..56.5] Y[46.6..54.7] Z[3.3..15.0]` | `STL` |
| `-X` | `X = 54.26` mm | `239.0` mm² | `X[54.3..54.3] Y[32.7..71.6] Z[0.4..15.0]` | `STL` |
| `-X` | `X = 61.26` mm | `67.8` mm² | `X[61.3..61.3] Y[46.6..62.9] Z[3.3..15.0]` | `STL` |
| `-X` | `X = 60.86` mm | `10.3` mm² | `X[60.9..60.9] Y[48.1..53.0] Z[8.6..13.4]` | `STL` |
| `+Y` | `Y = 62.86` mm | `45.5` mm² | `X[57.1..66.9] Y[62.9..62.9] Z[2.2..9.2]` | `STL` |
| `+Y` | `Y = 54.56` mm | `33.9` mm² | `X[54.3..64.3] Y[54.6..54.6] Z[4.4..11.0]` | `STL` |
| `-Y` | `Y = 46.56` mm | `61.5` mm² | `X[54.3..66.9] Y[46.6..46.6] Z[1.9..11.0]` | `STL` |
| `-Y` | `Y = 57.67` mm | `15.6` mm² | `X[54.3..66.9] Y[57.7..57.7] Z[8.0..9.2]` | `STL` |
| `+Z` | `Z = 2.25` mm | `168.2` mm² | `X[54.7..66.9] Y[32.3..64.6] Z[2.2..2.2]` | `STL` |
| `+Z` | `Z = 9.23` mm | `81.3` mm² | `X[54.3..66.9] Y[57.7..68.6] Z[9.2..9.2]` | `STL` |
| `+Z` | `Z = 7.98` mm | `30.5` mm² | `X[56.9..61.3] Y[57.7..68.6] Z[8.0..8.0]` | `STL` |
| `-Z` | `Z = -0.00` mm | `348.9` mm² | `X[54.7..66.5] Y[35.0..66.2] Z[0.0..0.0]` | `STL` |
| `-Z` | `Z = 8.00` mm | `30.5` mm² | `X[56.9..66.9] Y[57.7..68.6] Z[8.0..8.0]` | `STL` |

### 5.4 Major Angled Planar Faces (Chamfers, Gussets & Ramps)

| Center (X, Y, Z mm) | Unit Normal | Angle from Z | Area | Source |
|---|---|---|---|---|
| `58.16, 68.71, 2.14` | `[0.0, 0.707, -0.707]` | `45.0°` | `45.0` mm² | `STL` |
| `60.58, 33.30, 1.26` | `[0.0, -0.707, -0.707]` | `45.0°` | `34.9` mm² | `STL` |
| `58.93, 68.84, 5.45` | `[0.707, 0.5, 0.5]` | `60.0°` | `32.7` mm² | `STL` |
| `59.08, 64.59, 7.22` | `[0.707, -0.0, 0.707]` | `45.0°` | `21.0` mm² | `STL` |
| `66.66, 50.56, 0.20` | `[0.707, 0.0, -0.707]` | `45.0°` | `18.2` mm² | `STL` |
| `54.46, 50.56, 0.20` | `[-0.707, 0.0, -0.707]` | `45.0°` | `18.2` mm² | `STL` |

## 6. Reference Photos

- [`references/photos/tech2c_original/bowden_drive.jpg`](../../references/photos/tech2c_original/bowden_drive.jpg)

## 7. Suggested SolidCraft Modelling Order & Editable Parameters

### Modelling Order
1. Profile extrusion (`12.6 × 39.25 × 14.99 mm`) with pivot hole, bearing pocket, and tension screw slot.

### Recommended Editable Parameters (for Parametric Rebuild / Web Configurator)
- `arm_len` (`39.25 mm`)

## 8. Critical Fits, Print Orientation & Open Questions

- **Critical fits:** Superseded by metal MK8 extruder.
- **Print orientation:** Flat side on bed.
- **Open questions:**
- Low priority.

## 9. Acceptance Checks (Target Rebuild vs. Source STL)

| Check | Target Value | Allowed Tolerance |
|---|---|---|
| Bounding box (`ΔX × ΔY × ΔZ`) | `12.60 × 39.25 × 14.99 mm` | `±0.05 mm` per axis |
| Volume | `2,291.4 mm³` | `±1.0%` (`2,268.5..2,314.3 mm³`) |
| Primary holes / bores | `X` (50.56, 11.00) Ø2.75, `X` (66.06, 5.50) Ø3.30 | Center `±0.05 mm`, Ø `±0.05 mm` |
| Max surface deviation vs. STL | `original/tech2c/stl/Bowden_Idler.stl` | **`≤ 0.10 mm`** (95th pct `≤ 0.05 mm`; excl. intentional bug-fixes like non-manifold repair) |
| Watertightness | Single closed solid | `closed = true`, `0` non-manifold edges |

*Self-test note:* Primary envelope, plane heights, bore diameters, centers, and cross-section profile are fully specified across Sections 3–5 and both embedded images. Minor decorative corner radii `< 1.5 mm` not flagged in §5.2 should be matched visually against the Top/Front/Side drawings (`images/Bowden_Idler_drawing.png`) and verified by the `≤ 0.10 mm` surface-deviation check.
