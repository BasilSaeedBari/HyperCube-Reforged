# BED-001 — `Bed_Support_v1.1` Design Spec

> **Status / Qty:** `4 (active)` | **Source STL:** `original/tech2c/stl/Bed_Support_v1.1.stl` | **Existing `.sc` counterpart:** `cad/as_built/printed_parts/Bed_Support_v1.1.sc` | **Tag baseline:** `STL` (measured by `Vernier` via `trimesh`)

---

## 1. Purpose, Location & Mating Hardware

- **Purpose:** Supports the heated bed leveling springs and M3 thumb-screws.
- **Location in printer:** Mounted onto top faces of the bed carriage 2020 side rails (4 corners under the MK3 heated bed).
- **Mating parts & hardware:**
- `BED-RAILS` (`1× M5×10` + T-nut)
- `M3×30` leveling screw + spring + wing/thumb nut
- **Inferred / unconfirmed details:** Not directly visible in `my_printer` photos; qty 4 inferred from Tech2C BOM.

## 2. Source Metadata & Coordinate Frame

| Field | Value | Source |
|---|---|---|
| Source file | `original/tech2c/stl/Bed_Support_v1.1.stl` | `STL` |
| SHA-256 | `a451c86c58e9d58939906b750db0687618cbb7e35ac91849fb0d81d5a60e52f2` | `STL` |
| Licence | unknown — verify upstream Tech2C (Thingiverse 1752766) | `DIM` |
| Units | `mm` (verified vs. standard fasteners / rods / 2020) | `STD`/`STL` |
| Origin | `[0, 0, 0]` = native STL coordinate origin (bbox min `[-15.00, 0.00, -0.00]` mm) | `STL` |
| Axes | Right-handed (`+X`, `+Y`, `+Z` as stored in STL; print bed rests at `Z = -0.00 mm`) | `STL` |
| Converted-mesh `.sc` | `cad/as_built/printed_parts/Bed_Support_v1.1.sc` (`0` user parameters if converted mesh) | `CAD` |

## 3. Global Mesh Properties

| Property | Measured Value | Source |
|---|---|---|
| Bounding box min (`X, Y, Z`) | `[-15.00, 0.00, -0.00] mm` | `STL` |
| Bounding box max (`X, Y, Z`) | `[25.00, 25.00, 10.00] mm` | `STL` |
| Extents (`ΔX × ΔY × ΔZ`) | **`40.00 × 25.00 × 10.00 mm`** | `STL` |
| Volume | **`2,513.9 mm³`** (`2.51 cm³`) | `STL` |
| Surface area | `1,889.5 mm²` | `STL` |
| Center of mass | `[3.94, 11.93, 4.90] mm` | `STL` |
| Triangles / vertices | `1,716` tris / `856` verts | `STL` |
| Shells / Euler | `1` shell(s) / Euler `-2` | `STL` |
| Watertight / non-manifold edges | **`True`** / `0` non-manifold edges | `STL` |

## 4. Dimensioned Drawings & Isometric Views

![Dimensioned Top, Front, Side and Section A-A drawing of Bed_Support_v1.1](images/Bed_Support_v1.1_drawing.png)

![Solid shaded dual-angle isometric views of Bed_Support_v1.1](images/Bed_Support_v1.1_iso.png)

## 5. Measured Features (Every Detected Loop, Cradle, Wall & Chamfer)

### 5.1 Holes, Hex Nut Traps & Slots / Pockets (Dense Orthogonal Slicing)

| ID | Type | Axis | Center (mm) | Measured Size | Depth & Span (mm) | Thru/Blind | Likely Design Intent (Tag) | Source |
|---|---|---|---|---|---|---|---|---|
| `F1` | Circular hole/bore | `X` | Y=`15.00`, Z=`5.00` | Ø`5.30` mm | `5.01` (`-0.01..5.00`) | Blind / internal | M5 clearance (5.3–5.5 mm) (`STD`) | `STL` |
| `F2` | Circular hole/bore | `Y` | X=`-11.50`, Z=`5.00` | Ø`3.30` mm | `4.48` (`20.52..25.00`) | Blind / internal | M3 clearance (3.2–3.4 mm) (`STD`) | `STL` |

### 5.2 Partial Cylindrical Cradles, Rod Seats & Large Fillets

| ID | Surface | Axis | Center (mm) | Measured Ø (R) | Axial Span (mm) | Coverage | Fit RMSE | Source |
|---|---|---|---|---|---|---|---|---|
| — | *(None detected above threshold ≥ 60° concave / ≥ 90° convex)* | — | — | — | — | — | — | `STL` |

### 5.3 Major Axis-Aligned Planar Faces (Walls, Flanges & Steps)

| Facing | Plane Coordinate | Area | Bounding Span (mm) | Source |
|---|---|---|---|---|
| `+X` | `X = 5.00` mm | `177.9` mm² | `X[5.0..5.0] Y[5.0..25.0] Z[0.0..10.0]` | `STL` |
| `+X` | `X = 12.25` mm | `37.5` mm² | `X[12.2..12.2] Y[0.0..5.0] Z[2.5..10.0]` | `STL` |
| `+X` | `X = 25.00` mm | `21.5` mm² | `X[25.0..25.0] Y[0.0..5.0] Z[2.9..7.2]` | `STL` |
| `-X` | `X = 0.00` mm | `154.4` mm² | `X[-0.0..0.0] Y[2.9..20.5] Z[0.0..10.0]` | `STL` |
| `-X` | `X = 17.75` mm | `37.5` mm² | `X[17.8..17.8] Y[0.0..5.0] Z[2.5..10.0]` | `STL` |
| `-X` | `X = -15.00` mm | `19.3` mm² | `X[-15.0..-15.0] Y[20.5..25.0] Z[2.9..7.2]` | `STL` |
| `+Y` | `Y = 25.00` mm | `187.6` mm² | `X[-15.0..5.0] Y[25.0..25.0] Z[-0.0..10.0]` | `STL` |
| `+Y` | `Y = 5.00` mm | `154.9` mm² | `X[5.0..25.0] Y[5.0..5.0] Z[0.0..10.0]` | `STL` |
| `-Y` | `Y = 0.00` mm | `176.4` mm² | `X[2.9..25.0] Y[0.0..0.0] Z[0.0..10.0]` | `STL` |
| `-Y` | `Y = 20.50` mm | `137.6` mm² | `X[-15.0..-0.0] Y[20.5..20.5] Z[0.0..10.0]` | `STL` |
| `+Z` | `Z = 10.00` mm | `236.0` mm² | `X[-12.2..22.1] Y[0.0..25.0] Z[10.0..10.0]` | `STL` |
| `+Z` | `Z = 2.50` mm | `27.5` mm² | `X[12.2..17.8] Y[0.0..5.0] Z[2.5..2.5]` | `STL` |
| `-Z` | `Z = 0.00` mm | `263.5` mm² | `X[-12.2..22.1] Y[0.0..25.0] Z[-0.0..0.0]` | `STL` |

### 5.4 Major Angled Planar Faces (Chamfers, Gussets & Ramps)

| Center (X, Y, Z mm) | Unit Normal | Angle from Z | Area | Source |
|---|---|---|---|---|
| — | *(No large flat angled chamfers/gussets ≥ 18 mm²)* | — | — | `STL` |

## 6. Reference Photos

- [`references/photos/tech2c_original/Z_and_Bed.jpg`](../../references/photos/tech2c_original/Z_and_Bed.jpg)
- [`references/photos/tech2c_original/underside_view.jpg`](../../references/photos/tech2c_original/underside_view.jpg)

## 7. Suggested SolidCraft Modelling Order & Editable Parameters

### Modelling Order
1. L-shaped/tabbed flat plate (`40.0 × 25.0 × 10.0 mm`) with `1× M5` (`Ø5.3 mm`) T-slot hole and `1× M3` (`Ø3.3 mm`) leveling-screw hole.

### Recommended Editable Parameters (for Parametric Rebuild / Web Configurator)
- `tab_len` (`40.0 mm`)
- `m5_pitch` / offset
- `m3_hole_d` (`3.30 mm`)

## 8. Critical Fits, Print Orientation & Open Questions

- **Critical fits:** Clearance for leveling spring seat around M3 hole.
- **Print orientation:** Flat on build plate (`Z = 0`).
- **Open questions:**
- Confirm exact physical bed plate dimensions (`200×200` vs `214×214 mm`) and spring height (`+25 mm EST`).

## 9. Acceptance Checks (Target Rebuild vs. Source STL)

| Check | Target Value | Allowed Tolerance |
|---|---|---|
| Bounding box (`ΔX × ΔY × ΔZ`) | `40.00 × 25.00 × 10.00 mm` | `±0.05 mm` per axis |
| Volume | `2,513.9 mm³` | `±1.0%` (`2,488.8..2,539.0 mm³`) |
| Primary holes / bores | `X` (15.00, 5.00) Ø5.30, `Y` (-11.50, 5.00) Ø3.30 | Center `±0.05 mm`, Ø `±0.05 mm` |
| Max surface deviation vs. STL | `original/tech2c/stl/Bed_Support_v1.1.stl` | **`≤ 0.10 mm`** (95th pct `≤ 0.05 mm`; excl. intentional bug-fixes like non-manifold repair) |
| Watertightness | Single closed solid | `closed = true`, `0` non-manifold edges |

*Self-test note:* Primary envelope, plane heights, bore diameters, centers, and cross-section profile are fully specified across Sections 3–5 and both embedded images. Minor decorative corner radii `< 1.5 mm` not flagged in §5.2 should be matched visually against the Top/Front/Side drawings (`images/Bed_Support_v1.1_drawing.png`) and verified by the `≤ 0.10 mm` surface-deviation check.
