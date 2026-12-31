# Z-002 — `Z_Carriage_clamp_v1.1` Design Spec

> **Status / Qty:** `4 (legacy `As_Built` config)` | **Source STL:** `original/tech2c/stl/Z_Carriage_clamp_v1.1.stl` | **Existing `.sc` counterpart:** `cad/as_built/printed_parts/Z_Carriage_clamp_v1.1.sc` | **Tag baseline:** `STL` (measured by `Vernier` via `trimesh`)

---

## 1. Purpose, Location & Mating Hardware

- **Purpose:** Half-saddle clamping strap that captures `LM12LUU` against `Z_Carriage_v1.1`. Superseded by monolithic `Z-003`.
- **Location in printer:** Two clamps per `Z_Carriage_v1.1`, holding `LM12LUU` steel linear bearing.
- **Mating parts & hardware:**
- `Z_Carriage_v1.1` (`2× M3`, `26.00 mm` pitch)
- `LM12LUU` (`Ø21.00 mm` OD)
- **Inferred / unconfirmed details:** On user's printer, held on with zip-ties instead of M3 bolts (`9.29.17 PM (1).jpeg`).

## 2. Source Metadata & Coordinate Frame

| Field | Value | Source |
|---|---|---|
| Source file | `original/tech2c/stl/Z_Carriage_clamp_v1.1.stl` | `STL` |
| SHA-256 | `c7c2072e9a2b9be022cbec2c4e8c43b44a8bf1a3eaa1bf97db0c19c36c746bda` | `STL` |
| Licence | unknown — verify upstream Tech2C (Thingiverse 1752766) | `DIM` |
| Units | `mm` (verified vs. standard fasteners / rods / 2020) | `STD`/`STL` |
| Origin | `[0, 0, 0]` = native STL coordinate origin (bbox min `[-16.00, 0.00, 0.00]` mm) | `STL` |
| Axes | Right-handed (`+X`, `+Y`, `+Z` as stored in STL; print bed rests at `Z = 0.00 mm`) | `STL` |
| Converted-mesh `.sc` | `cad/as_built/printed_parts/Z_Carriage_clamp_v1.1.sc` (`0` user parameters if converted mesh) | `CAD` |

## 3. Global Mesh Properties

| Property | Measured Value | Source |
|---|---|---|
| Bounding box min (`X, Y, Z`) | `[-16.00, 0.00, 0.00] mm` | `STL` |
| Bounding box max (`X, Y, Z`) | `[16.00, 13.50, 12.00] mm` | `STL` |
| Extents (`ΔX × ΔY × ΔZ`) | **`32.00 × 13.50 × 12.00 mm`** | `STL` |
| Volume | **`1,770.0 mm³`** (`1.77 cm³`) | `STL` |
| Surface area | `1,647.4 mm²` | `STL` |
| Center of mass | `[0.00, 7.10, 6.00] mm` | `STL` |
| Triangles / vertices | `1,398` tris / `697` verts | `STL` |
| Shells / Euler | `1` shell(s) / Euler `-2` | `STL` |
| Watertight / non-manifold edges | **`True`** / `0` non-manifold edges | `STL` |

## 4. Dimensioned Drawings & Isometric Views

![Dimensioned Top, Front, Side and Section A-A drawing of Z_Carriage_clamp_v1.1](images/Z_Carriage_clamp_v1.1_drawing.png)

![Solid shaded dual-angle isometric views of Z_Carriage_clamp_v1.1](images/Z_Carriage_clamp_v1.1_iso.png)

## 5. Measured Features (Every Detected Loop, Cradle, Wall & Chamfer)

### 5.1 Holes, Hex Nut Traps & Slots / Pockets (Dense Orthogonal Slicing)

| ID | Type | Axis | Center (mm) | Measured Size | Depth & Span (mm) | Thru/Blind | Likely Design Intent (Tag) | Source |
|---|---|---|---|---|---|---|---|---|
| `F1` | Circular hole/bore | `Y` | X=`-13.00`, Z=`6.00` | Ø`3.30` mm | `4.94` (`0.00..4.94`) | Blind / internal | M3 clearance (3.2–3.4 mm) (`STD`) | `STL` |
| `F2` | Circular hole/bore | `Y` | X=`13.00`, Z=`6.00` | Ø`3.30` mm | `4.94` (`0.00..4.94`) | Blind / internal | M3 clearance (3.2–3.4 mm) (`STD`) | `STL` |

### 5.2 Partial Cylindrical Cradles, Rod Seats & Large Fillets

| ID | Surface | Axis | Center (mm) | Measured Ø (R) | Axial Span (mm) | Coverage | Fit RMSE | Source |
|---|---|---|---|---|---|---|---|---|
| `C1` | Concave cradle/bore | `Z` | X=`-0.00`, Y=`0.00` | Ø`21.00` (`R=10.50`) | `12.00` (`0.00..12.00`) | `78.8°` | `0.000` | `STL` |
| `C2` | Concave cradle/bore | `Z` | X=`0.00`, Y=`0.00` | Ø`21.00` (`R=10.50`) | `12.00` (`0.00..12.00`) | `78.8°` | `0.000` | `STL` |

### 5.3 Major Axis-Aligned Planar Faces (Walls, Flanges & Steps)

| Facing | Plane Coordinate | Area | Bounding Span (mm) | Source |
|---|---|---|---|---|
| `+X` | `X = 16.00` mm | `60.0` mm² | `X[16.0..16.0] Y[0.0..5.0] Z[0.0..12.0]` | `STL` |
| `+X` | `X = 10.00` mm | `16.4` mm² | `X[10.0..10.0] Y[5.0..10.5] Z[4.5..7.5]` | `STL` |
| `-X` | `X = -16.00` mm | `60.0` mm² | `X[-16.0..-16.0] Y[0.0..5.0] Z[0.0..12.0]` | `STL` |
| `-X` | `X = -10.00` mm | `16.4` mm² | `X[-10.0..-10.0] Y[5.0..10.5] Z[4.5..7.5]` | `STL` |
| `+Y` | `Y = 5.00` mm | `72.9` mm² | `X[-16.0..16.0] Y[5.0..5.0] Z[0.0..12.0]` | `STL` |
| `+Y` | `Y = 13.49` mm | `17.4` mm² | `X[-0.7..0.7] Y[13.5..13.5] Z[0.0..12.0]` | `STL` |
| `-Y` | `Y = 0.00` mm | `114.9` mm² | `X[-16.0..16.0] Y[0.0..0.0] Z[0.0..12.0]` | `STL` |
| `-Y` | `Y = 10.49` mm | `12.4` mm² | `X[-0.5..0.5] Y[10.5..10.5] Z[0.0..12.0]` | `STL` |
| `+Z` | `Z = 12.00` mm | `184.5` mm² | `X[-16.0..16.0] Y[0.0..13.5] Z[12.0..12.0]` | `STL` |
| `-Z` | `Z = 0.00` mm | `184.5` mm² | `X[-16.0..16.0] Y[0.0..13.5] Z[0.0..0.0]` | `STL` |

### 5.4 Major Angled Planar Faces (Chamfers, Gussets & Ramps)

| Center (X, Y, Z mm) | Unit Normal | Angle from Z | Area | Source |
|---|---|---|---|---|
| `8.87, 10.93, 6.00` | `[0.382, 0.924, 0.0]` | `90.0°` | `94.6` mm² | `STL` |
| `-8.87, 10.93, 6.00` | `[-0.382, 0.924, 0.0]` | `90.0°` | `94.6` mm² | `STL` |
| `-12.71, 7.18, 9.53` | `[-0.6, 0.0, -0.8]` | `36.9°` | `31.8` mm² | `STL` |
| `12.71, 7.18, 9.53` | `[0.6, 0.0, -0.8]` | `36.9°` | `31.8` mm² | `STL` |
| `12.71, 7.18, 2.47` | `[0.6, 0.0, 0.8]` | `36.9°` | `31.8` mm² | `STL` |
| `-12.71, 7.18, 2.47` | `[-0.6, 0.0, 0.8]` | `36.9°` | `31.8` mm² | `STL` |

## 6. Reference Photos

- [`references/photos/my_printer/WhatsApp Image 2026-12-29 at 9.29.17 PM (1).jpeg`](../../references/photos/my_printer/WhatsApp%20Image%202026-12-29%20at%209.29.17%20PM%20%281%29.jpeg)
- [`references/photos/tech2c_original/Z_and_Bed.jpg`](../../references/photos/tech2c_original/Z_and_Bed.jpg)

## 7. Suggested SolidCraft Modelling Order & Editable Parameters

### Modelling Order
1. Simple extrusion (`32.0 × 13.5 × 12.0 mm`) with `Ø21.00 mm` concave saddle cut and `2× Ø3.30 mm` M3 bolt holes (`26.00 mm` pitch).

### Recommended Editable Parameters (for Parametric Rebuild / Web Configurator)
- `bearing_od` (`21.00 mm`)
- `bolt_pitch` (`26.00 mm`)
- `clamp_w` (`13.50 mm`)

## 8. Critical Fits, Print Orientation & Open Questions

- **Critical fits:** Exact `Ø21.00 mm` cylinder tangency with `LM12LUU` OD (`0` radial interference in math; triggers SMLib tangent-check skip).
- **Print orientation:** Side face (`Z = 0`) flat on build plate.
- **Open questions:**
- No open issues; superseded by `Z-003`.

## 9. Acceptance Checks (Target Rebuild vs. Source STL)

| Check | Target Value | Allowed Tolerance |
|---|---|---|
| Bounding box (`ΔX × ΔY × ΔZ`) | `32.00 × 13.50 × 12.00 mm` | `±0.05 mm` per axis |
| Volume | `1,770.0 mm³` | `±1.0%` (`1,752.3..1,787.7 mm³`) |
| Primary holes / bores | `Y` (-13.00, 6.00) Ø3.30, `Y` (13.00, 6.00) Ø3.30 | Center `±0.05 mm`, Ø `±0.05 mm` |
| Max surface deviation vs. STL | `original/tech2c/stl/Z_Carriage_clamp_v1.1.stl` | **`≤ 0.10 mm`** (95th pct `≤ 0.05 mm`; excl. intentional bug-fixes like non-manifold repair) |
| Watertightness | Single closed solid | `closed = true`, `0` non-manifold edges |

*Self-test note:* Primary envelope, plane heights, bore diameters, centers, and cross-section profile are fully specified across Sections 3–5 and both embedded images. Minor decorative corner radii `< 1.5 mm` not flagged in §5.2 should be matched visually against the Top/Front/Side drawings (`images/Z_Carriage_clamp_v1.1_drawing.png`) and verified by the `≤ 0.10 mm` surface-deviation check.
