# XY-010 — `X_Carriage_beltclamp` Design Spec

> **Status / Qty:** `1 (active)` | **Source STL:** `original/tech2c/stl/X_Carriage_beltclamp.stl` | **Existing `.sc` counterpart:** `cad/as_built/printed_parts/X_Carriage_beltclamp.sc` | **Tag baseline:** `STL` (measured by `Vernier` via `trimesh`)

---

## 1. Purpose, Location & Mating Hardware

- **Purpose:** Simple 3-hole clamping bar pinning both GT2 belt ends against `X_Carriage_v1.2`.
- **Location in printer:** Clamped onto the `-X` tower of `X_Carriage_v1.2`.
- **Mating parts & hardware:**
- `X_Carriage_v1.2` (`3× M3×10`, `13.25 mm` pitch)
- **Inferred / unconfirmed details:** Confirmed `1` bar with `3×` screws in `X_carriage.jpg`.

## 2. Source Metadata & Coordinate Frame

| Field | Value | Source |
|---|---|---|
| Source file | `original/tech2c/stl/X_Carriage_beltclamp.stl` | `STL` |
| SHA-256 | `93fb561bd31ee2b4117fc4b52d88d59409c5daa816f94c16203525d25920cd15` | `STL` |
| Licence | unknown — verify upstream Tech2C (Thingiverse 1752766) | `DIM` |
| Units | `mm` (verified vs. standard fasteners / rods / 2020) | `STD`/`STL` |
| Origin | `[0, 0, 0]` = native STL coordinate origin (bbox min `[-3.00, -16.00, 0.00]` mm) | `STL` |
| Axes | Right-handed (`+X`, `+Y`, `+Z` as stored in STL; print bed rests at `Z = 0.00 mm`) | `STL` |
| Converted-mesh `.sc` | `cad/as_built/printed_parts/X_Carriage_beltclamp.sc` (`0` user parameters if converted mesh) | `CAD` |

## 3. Global Mesh Properties

| Property | Measured Value | Source |
|---|---|---|
| Bounding box min (`X, Y, Z`) | `[-3.00, -16.00, 0.00] mm` | `STL` |
| Bounding box max (`X, Y, Z`) | `[3.00, 16.00, 2.50] mm` | `STL` |
| Extents (`ΔX × ΔY × ΔZ`) | **`6.00 × 32.00 × 2.50 mm`** | `STL` |
| Volume | **`413.7 mm³`** (`0.41 cm³`) | `STL` |
| Surface area | `572.3 mm²` | `STL` |
| Center of mass | `[0.00, -0.00, 1.28] mm` | `STL` |
| Triangles / vertices | `2,336` tris / `1,164` verts | `STL` |
| Shells / Euler | `1` shell(s) / Euler `-4` | `STL` |
| Watertight / non-manifold edges | **`True`** / `0` non-manifold edges | `STL` |

## 4. Dimensioned Drawings & Isometric Views

![Dimensioned Top, Front, Side and Section A-A drawing of X_Carriage_beltclamp](images/X_Carriage_beltclamp_drawing.png)

![Solid shaded dual-angle isometric views of X_Carriage_beltclamp](images/X_Carriage_beltclamp_iso.png)

## 5. Measured Features (Every Detected Loop, Cradle, Wall & Chamfer)

### 5.1 Holes, Hex Nut Traps & Slots / Pockets (Dense Orthogonal Slicing)

| ID | Type | Axis | Center (mm) | Measured Size | Depth & Span (mm) | Thru/Blind | Likely Design Intent (Tag) | Source |
|---|---|---|---|---|---|---|---|---|
| `F1` | Circular hole/bore | `Z` | X=`-0.00`, Y=`-13.25` | Ø`3.01` mm | `2.13` (`0.37..2.50`) | Blind / internal | M3 self-tap / snug clearance (`EST`) | `STL` |
| `F2` | Circular hole/bore | `Z` | X=`0.00`, Y=`-0.00` | Ø`3.01` mm | `2.13` (`0.37..2.50`) | Blind / internal | M3 self-tap / snug clearance (`EST`) | `STL` |
| `F3` | Circular hole/bore | `Z` | X=`-0.00`, Y=`13.25` | Ø`3.01` mm | `2.13` (`0.37..2.50`) | Blind / internal | M3 self-tap / snug clearance (`EST`) | `STL` |

### 5.2 Partial Cylindrical Cradles, Rod Seats & Large Fillets

| ID | Surface | Axis | Center (mm) | Measured Ø (R) | Axial Span (mm) | Coverage | Fit RMSE | Source |
|---|---|---|---|---|---|---|---|---|
| — | *(None detected above threshold ≥ 60° concave / ≥ 90° convex)* | — | — | — | — | — | — | `STL` |

### 5.3 Major Axis-Aligned Planar Faces (Walls, Flanges & Steps)

| Facing | Plane Coordinate | Area | Bounding Span (mm) | Source |
|---|---|---|---|---|
| `+X` | `X = 3.00` mm | `64.0` mm² | `X[3.0..3.0] Y[-16.0..16.0] Z[0.5..2.5]` | `STL` |
| `-X` | `X = -3.00` mm | `64.0` mm² | `X[-3.0..-3.0] Y[-16.0..16.0] Z[0.5..2.5]` | `STL` |
| `+Y` | `Y = 16.00` mm | `12.0` mm² | `X[-3.0..3.0] Y[16.0..16.0] Z[0.5..2.5]` | `STL` |
| `-Y` | `Y = -16.00` mm | `12.0` mm² | `X[-3.0..3.0] Y[-16.0..-16.0] Z[0.5..2.5]` | `STL` |
| `+Z` | `Z = 2.50` mm | `170.8` mm² | `X[-3.0..3.0] Y[-16.0..16.0] Z[2.5..2.5]` | `STL` |
| `-Z` | `Z = -0.00` mm | `117.3` mm² | `X[-2.5..2.5] Y[-15.5..15.5] Z[0.0..0.0]` | `STL` |

### 5.4 Major Angled Planar Faces (Chamfers, Gussets & Ramps)

| Center (X, Y, Z mm) | Unit Normal | Angle from Z | Area | Source |
|---|---|---|---|---|
| `-2.75, 0.00, 0.25` | `[-0.707, 0.0, -0.707]` | `45.0°` | `22.3` mm² | `STL` |
| `2.75, 0.00, 0.25` | `[0.707, 0.0, -0.707]` | `45.0°` | `22.3` mm² | `STL` |

## 6. Reference Photos

- [`references/photos/tech2c_original/X_carriage.jpg`](../../references/photos/tech2c_original/X_carriage.jpg)

## 7. Suggested SolidCraft Modelling Order & Editable Parameters

### Modelling Order
1. Rounded-end bar (`6.0 × 32.0 × 2.5 mm`) with `3× Ø3.0 mm` holes at `Y = -13.25, 0.0, +13.25 mm`.

### Recommended Editable Parameters (for Parametric Rebuild / Web Configurator)
- `hole_pitch` (`13.25 mm`)
- `bar_w` (`6.00 mm`), `bar_t` (`2.50 mm`)

## 8. Critical Fits, Print Orientation & Open Questions

- **Critical fits:** Matches `X_Carriage_v1.2` `3× M3` holes (`13.25 mm` pitch).
- **Print orientation:** Flat on bed (`Z = 0`).
- **Open questions:**
- No open issues.

## 9. Acceptance Checks (Target Rebuild vs. Source STL)

| Check | Target Value | Allowed Tolerance |
|---|---|---|
| Bounding box (`ΔX × ΔY × ΔZ`) | `6.00 × 32.00 × 2.50 mm` | `±0.05 mm` per axis |
| Volume | `413.7 mm³` | `±1.0%` (`409.6..417.8 mm³`) |
| Primary holes / bores | `Z` (-0.00, -13.25) Ø3.01, `Z` (0.00, -0.00) Ø3.01, `Z` (-0.00, 13.25) Ø3.01 | Center `±0.05 mm`, Ø `±0.05 mm` |
| Max surface deviation vs. STL | `original/tech2c/stl/X_Carriage_beltclamp.stl` | **`≤ 0.10 mm`** (95th pct `≤ 0.05 mm`; excl. intentional bug-fixes like non-manifold repair) |
| Watertightness | Single closed solid | `closed = true`, `0` non-manifold edges |

*Self-test note:* Primary envelope, plane heights, bore diameters, centers, and cross-section profile are fully specified across Sections 3–5 and both embedded images. Minor decorative corner radii `< 1.5 mm` not flagged in §5.2 should be matched visually against the Top/Front/Side drawings (`images/X_Carriage_beltclamp_drawing.png`) and verified by the `≤ 0.10 mm` surface-deviation check.
