# EL-LCD-MNT — `RepRapDiscount_Smart_Controller_mount` Design Spec

> **Status / Qty:** `2 (active — converted as `RepRapDiscount_LCD_mount.sc`)` | **Source STL:** `original/community/RepRapDiscount_Smart_Controller_mount.stl` | **Existing `.sc` counterpart:** `cad/as_built/printed_parts/RepRapDiscount_LCD_mount.sc` | **Tag baseline:** `STL` (measured by `Vernier` via `trimesh`)

---

## 1. Purpose, Location & Mating Hardware

- **Purpose:** Pair of L-angled brackets mounting the red RepRapDiscount Smart Controller 2004 LCD PCB to the front bottom rail.
- **Location in printer:** Front bottom 2020 X-rail, tilted at `32.7°` (`1.0 rad`).
- **Mating parts & hardware:**
- `Rail_2020_X` front bottom (`M5` + T-nut)
- `LCD2004 PCB` (`150 × 55 mm`, `APPROX`)
- **Inferred / unconfirmed details:** Confirmed pink/red LCD brackets at bottom front in `9.29.20 PM.jpeg`.

## 2. Source Metadata & Coordinate Frame

| Field | Value | Source |
|---|---|---|
| Source file | `original/community/RepRapDiscount_Smart_Controller_mount.stl` | `STL` |
| SHA-256 | `a2b29c858f85484ffb398562f5dc7ad1bf7c7d2a3e6f81fe842b39e9abd8095b` | `STL` |
| Licence | unknown — verify upstream source | `DIM` |
| Units | `mm` (verified vs. standard fasteners / rods / 2020) | `STD`/`STL` |
| Origin | `[0, 0, 0]` = native STL coordinate origin (bbox min `[-4.00, -19.57, 0.00]` mm) | `STL` |
| Axes | Right-handed (`+X`, `+Y`, `+Z` as stored in STL; print bed rests at `Z = 0.00 mm`) | `STL` |
| Converted-mesh `.sc` | `cad/as_built/printed_parts/RepRapDiscount_LCD_mount.sc` (`0` user parameters if converted mesh) | `CAD` |

## 3. Global Mesh Properties

| Property | Measured Value | Source |
|---|---|---|
| Bounding box min (`X, Y, Z`) | `[-4.00, -19.57, 0.00] mm` | `STL` |
| Bounding box max (`X, Y, Z`) | `[21.66, 60.00, 10.00] mm` | `STL` |
| Extents (`ΔX × ΔY × ΔZ`) | **`25.66 × 79.57 × 10.00 mm`** | `STL` |
| Volume | **`5,563.0 mm³`** (`5.56 cm³`) | `STL` |
| Surface area | `4,145.4 mm²` | `STL` |
| Center of mass | `[5.71, 19.96, 4.77] mm` | `STL` |
| Triangles / vertices | `2,302` tris / `1,143` verts | `STL` |
| Shells / Euler | `1` shell(s) / Euler `-8` | `STL` |
| Watertight / non-manifold edges | **`True`** / `0` non-manifold edges | `STL` |

## 4. Dimensioned Drawings & Isometric Views

![Dimensioned Top, Front, Side and Section A-A drawing of RepRapDiscount_Smart_Controller_mount](images/RepRapDiscount_Smart_Controller_mount_drawing.png)

![Solid shaded dual-angle isometric views of RepRapDiscount_Smart_Controller_mount](images/RepRapDiscount_Smart_Controller_mount_iso.png)

## 5. Measured Features (Every Detected Loop, Cradle, Wall & Chamfer)

### 5.1 Holes, Hex Nut Traps & Slots / Pockets (Dense Orthogonal Slicing)

| ID | Type | Axis | Center (mm) | Measured Size | Depth & Span (mm) | Thru/Blind | Likely Design Intent (Tag) | Source |
|---|---|---|---|---|---|---|---|---|
| `F1` | Circular hole/bore | `X` | Y=`6.25`, Z=`5.00` | Ø`3.50` mm | `5.02` (`-4.00..1.02`) | Blind / internal | M3 clearance (3.2–3.4 mm) (`STD`) | `STL` |
| `F2` | Circular hole/bore | `X` | Y=`56.00`, Z=`5.00` | Ø`3.50` mm | `5.02` (`-4.00..1.02`) | Blind / internal | M3 clearance (3.2–3.4 mm) (`STD`) | `STL` |
| `F3` | Slot / pocket / inner loop | `Z` | X=`2.25`, Y=`6.25` | `2.50 × 6.00` mm | `3.33` (`6.67..10.00`) | Blind / internal | Verify mating feature (`UNKNOWN`) | `STL` |
| `F4` | Slot / pocket / inner loop | `Z` | X=`2.25`, Y=`56.00` | `2.50 × 6.00` mm | `3.33` (`6.67..10.00`) | Blind / internal | Verify mating feature (`UNKNOWN`) | `STL` |
| `F5` | Slot / pocket / inner loop | `Z` | X=`10.29`, Y=`17.55` | `10.59 × 23.17` mm | `2.84` (`0.49..3.33`) | Blind / internal | Ø10 mm smooth rod / T8 barrel bore (`STD`) | `STL` |

### 5.2 Partial Cylindrical Cradles, Rod Seats & Large Fillets

| ID | Surface | Axis | Center (mm) | Measured Ø (R) | Axial Span (mm) | Coverage | Fit RMSE | Source |
|---|---|---|---|---|---|---|---|---|
| — | *(None detected above threshold ≥ 60° concave / ≥ 90° convex)* | — | — | — | — | — | — | `STL` |

### 5.3 Major Axis-Aligned Planar Faces (Walls, Flanges & Steps)

| Facing | Plane Coordinate | Area | Bounding Span (mm) | Source |
|---|---|---|---|---|
| `+X` | `X = 5.00` mm | `373.1` mm² | `X[5.0..5.0] Y[6.0..60.0] Z[0.5..10.0]` | `STL` |
| `+X` | `X = 1.00` mm | `71.9` mm² | `X[1.0..1.0] Y[3.2..59.0] Z[1.5..10.0]` | `STL` |
| `-X` | `X = -0.00` mm | `379.3` mm² | `X[0.0..0.0] Y[-1.7..52.0] Z[0.5..10.0]` | `STL` |
| `-X` | `X = -4.00` mm | `132.8` mm² | `X[-4.0..-4.0] Y[2.2..60.0] Z[0.5..10.0]` | `STL` |
| `-X` | `X = 3.50` mm | `71.9` mm² | `X[3.5..3.5] Y[3.2..59.0] Z[1.5..10.0]` | `STL` |
| `+Y` | `Y = 60.00` mm | `85.5` mm² | `X[-4.0..5.0] Y[60.0..60.0] Z[0.5..10.0]` | `STL` |
| `+Y` | `Y = 10.25` mm | `38.0` mm² | `X[-4.0..0.0] Y[10.2..10.2] Z[0.5..10.0]` | `STL` |
| `+Y` | `Y = 3.25` mm | `16.8` mm² | `X[1.0..3.5] Y[3.2..3.2] Z[3.3..10.0]` | `STL` |
| `-Y` | `Y = 52.00` mm | `38.0` mm² | `X[-4.0..0.0] Y[52.0..52.0] Z[0.5..10.0]` | `STL` |
| `-Y` | `Y = 2.25` mm | `38.0` mm² | `X[-4.0..0.0] Y[2.2..2.2] Z[0.5..10.0]` | `STL` |
| `-Y` | `Y = 59.00` mm | `16.8` mm² | `X[1.0..3.5] Y[59.0..59.0] Z[3.3..10.0]` | `STL` |
| `+Z` | `Z = 10.00` mm | `527.0` mm² | `X[-4.0..21.7] Y[-19.6..60.0] Z[10.0..10.0]` | `STL` |
| `+Z` | `Z = 4.00` mm | `95.9` mm² | `X[0.0..15.4] Y[-13.3..30.4] Z[4.0..4.0]` | `STL` |
| `-Z` | `Z = -0.00` mm | `523.1` mm² | `X[-3.5..21.0] Y[-18.9..59.5] Z[0.0..0.0]` | `STL` |

### 5.4 Major Angled Planar Faces (Chamfers, Gussets & Ramps)

| Center (X, Y, Z mm) | Unit Normal | Angle from Z | Area | Source |
|---|---|---|---|---|
| `13.33, 23.65, 5.25` | `[0.839, 0.545, 0.0]` | `90.0°` | `290.6` mm² | `STL` |
| `10.29, 20.99, 5.25` | `[-0.839, -0.545, 0.0]` | `90.0°` | `184.6` mm² | `STL` |
| `5.73, -10.55, 4.95` | `[-0.839, -0.545, 0.0]` | `90.0°` | `172.1` mm² | `STL` |
| `10.34, -8.46, 4.92` | `[0.839, 0.545, 0.0]` | `90.0°` | `160.0` mm² | `STL` |
| `13.28, 5.37, 4.92` | `[0.545, -0.839, -0.0]` | `90.0°` | `160.0` mm² | `STL` |
| `10.43, 9.49, 4.65` | `[-0.545, 0.839, 0.0]` | `90.0°` | `85.8` mm² | `STL` |
| `5.08, 13.41, 7.00` | `[0.839, 0.545, 0.0]` | `90.0°` | `85.1` mm² | `STL` |
| `6.56, 20.31, 7.00` | `[-0.839, -0.545, 0.0]` | `90.0°` | `85.1` mm² | `STL` |

## 6. Reference Photos

- [`references/photos/my_printer/WhatsApp Image 2026-12-29 at 9.29.20 PM.jpeg`](../../references/photos/my_printer/WhatsApp%20Image%202026-12-29%20at%209.29.20%20PM.jpeg)

## 7. Suggested SolidCraft Modelling Order & Editable Parameters

### Modelling Order
1. Extrude side profile (`25.66 × 79.57 mm`, `10.00 mm` thick) at `32.7°` tilt angle with lower 2020 rail tab and PCB mounting holes.

### Recommended Editable Parameters (for Parametric Rebuild / Web Configurator)
- `tilt_deg` (`32.7°`)
- `bracket_t` (`10.00 mm`)
- `rail_hole_d` (`5.3 mm` M5)

## 8. Critical Fits, Print Orientation & Open Questions

- **Critical fits:** Two brackets spaced to match LCD2004 PCB outer corner holes.
- **Print orientation:** Side face (`Z = 0`) flat on bed; no supports.
- **Open questions:**
- Verify upstream source/license.
- Verify exact spacing between left & right brackets on physical printer.

## 9. Acceptance Checks (Target Rebuild vs. Source STL)

| Check | Target Value | Allowed Tolerance |
|---|---|---|
| Bounding box (`ΔX × ΔY × ΔZ`) | `25.66 × 79.57 × 10.00 mm` | `±0.05 mm` per axis |
| Volume | `5,563.0 mm³` | `±1.0%` (`5,507.4..5,618.6 mm³`) |
| Primary holes / bores | `X` (6.25, 5.00) Ø3.50, `X` (56.00, 5.00) Ø3.50 | Center `±0.05 mm`, Ø `±0.05 mm` |
| Max surface deviation vs. STL | `original/community/RepRapDiscount_Smart_Controller_mount.stl` | **`≤ 0.10 mm`** (95th pct `≤ 0.05 mm`; excl. intentional bug-fixes like non-manifold repair) |
| Watertightness | Single closed solid | `closed = true`, `0` non-manifold edges |

*Self-test note:* Primary envelope, plane heights, bore diameters, centers, and cross-section profile are fully specified across Sections 3–5 and both embedded images. Minor decorative corner radii `< 1.5 mm` not flagged in §5.2 should be matched visually against the Top/Front/Side drawings (`images/RepRapDiscount_Smart_Controller_mount_drawing.png`) and verified by the `≤ 0.10 mm` surface-deviation check.
