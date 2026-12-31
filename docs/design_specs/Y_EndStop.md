# XY-008 — `Y_EndStop` Design Spec

> **Status / Qty:** `0 (legacy superseded by `EndStopNano_8mm`, mesh-only)` | **Source STL:** `original/tech2c/stl/Y_EndStop.stl` | **Existing `.sc` counterpart:** `*(none — mesh-only)*` | **Tag baseline:** `STL` (measured by `Vernier` via `trimesh`)

---

## 1. Purpose, Location & Mating Hardware

- **Purpose:** Slim flat plate (`24.0 × 11.45 × 5.0 mm`) mounting a Y endstop switch with `2× Ø3.0 mm` holes (`19.00 mm` pitch).
- **Location in printer:** Tech2C original Y-endstop bracket.
- **Mating parts & hardware:**
- Y endstop microswitch
- **Inferred / unconfirmed details:** Superseded by `EndStopNano_8mm` on user's printer.

## 2. Source Metadata & Coordinate Frame

| Field | Value | Source |
|---|---|---|
| Source file | `original/tech2c/stl/Y_EndStop.stl` | `STL` |
| SHA-256 | `79c160f937d2543457611a5011becb732f798b94877c6ea271362317bd8d7aea` | `STL` |
| Licence | unknown — verify upstream Tech2C (Thingiverse 1752766) | `DIM` |
| Units | `mm` (verified vs. standard fasteners / rods / 2020) | `STD`/`STL` |
| Origin | `[0, 0, 0]` = native STL coordinate origin (bbox min `[-12.00, -5.50, 0.00]` mm) | `STL` |
| Axes | Right-handed (`+X`, `+Y`, `+Z` as stored in STL; print bed rests at `Z = 0.00 mm`) | `STL` |
| Converted-mesh `.sc` | `*(none — mesh-only)*` (`0` user parameters if converted mesh) | `CAD` |

## 3. Global Mesh Properties

| Property | Measured Value | Source |
|---|---|---|
| Bounding box min (`X, Y, Z`) | `[-12.00, -5.50, 0.00] mm` | `STL` |
| Bounding box max (`X, Y, Z`) | `[12.00, 5.95, 5.00] mm` | `STL` |
| Extents (`ΔX × ΔY × ΔZ`) | **`24.00 × 11.45 × 5.00 mm`** | `STL` |
| Volume | **`387.2 mm³`** (`0.39 cm³`) | `STL` |
| Surface area | `591.3 mm²` | `STL` |
| Center of mass | `[-0.00, -0.84, 2.50] mm` | `STL` |
| Triangles / vertices | `2,158` tris / `1,077` verts | `STL` |
| Shells / Euler | `1` shell(s) / Euler `-2` | `STL` |
| Watertight / non-manifold edges | **`True`** / `0` non-manifold edges | `STL` |

## 4. Dimensioned Drawings & Isometric Views

![Dimensioned Top, Front, Side and Section A-A drawing of Y_EndStop](images/Y_EndStop_drawing.png)

![Solid shaded dual-angle isometric views of Y_EndStop](images/Y_EndStop_iso.png)

## 5. Measured Features (Every Detected Loop, Cradle, Wall & Chamfer)

### 5.1 Holes, Hex Nut Traps & Slots / Pockets (Dense Orthogonal Slicing)

| ID | Type | Axis | Center (mm) | Measured Size | Depth & Span (mm) | Thru/Blind | Likely Design Intent (Tag) | Source |
|---|---|---|---|---|---|---|---|---|
| `F1` | Circular hole/bore | `Y` | X=`-9.50`, Z=`2.50` | Ø`3.00` mm | `2.09` (`-5.50..-3.41`) | Blind / internal | M3 self-tap / snug clearance (`EST`) | `STL` |
| `F2` | Circular hole/bore | `Y` | X=`9.50`, Z=`2.50` | Ø`3.00` mm | `2.09` (`-5.50..-3.41`) | Blind / internal | M3 self-tap / snug clearance (`EST`) | `STL` |

### 5.2 Partial Cylindrical Cradles, Rod Seats & Large Fillets

| ID | Surface | Axis | Center (mm) | Measured Ø (R) | Axial Span (mm) | Coverage | Fit RMSE | Source |
|---|---|---|---|---|---|---|---|---|
| `C1` | Concave cradle/bore | `Z` | X=`0.00`, Y=`0.00` | Ø`7.90` (`R=3.95`) | `5.00` (`0.00..5.00`) | `81.0°` | `0.000` | `STL` |
| `C2` | Concave cradle/bore | `Z` | X=`-0.00`, Y=`0.00` | Ø`7.90` (`R=3.95`) | `5.00` (`0.00..5.00`) | `79.3°` | `0.000` | `STL` |

### 5.3 Major Axis-Aligned Planar Faces (Walls, Flanges & Steps)

| Facing | Plane Coordinate | Area | Bounding Span (mm) | Source |
|---|---|---|---|---|
| `+X` | `X = 5.94` mm | `19.4` mm² | `X[5.9..5.9] Y[-3.5..0.4] Z[0.0..5.0]` | `STL` |
| `+X` | `X = -3.20` mm | `15.9` mm² | `X[-3.2..-3.2] Y[-5.5..-2.3] Z[0.0..5.0]` | `STL` |
| `+X` | `X = 12.00` mm | `10.0` mm² | `X[12.0..12.0] Y[-5.5..-3.5] Z[0.0..5.0]` | `STL` |
| `-X` | `X = -5.94` mm | `19.4` mm² | `X[-5.9..-5.9] Y[-3.5..0.4] Z[0.0..5.0]` | `STL` |
| `-X` | `X = 3.20` mm | `15.9` mm² | `X[3.2..3.2] Y[-5.5..-2.3] Z[0.0..5.0]` | `STL` |
| `-X` | `X = -12.00` mm | `10.0` mm² | `X[-12.0..-12.0] Y[-5.5..-3.5] Z[0.0..5.0]` | `STL` |
| `+Y` | `Y = -3.50` mm | `46.5` mm² | `X[-12.0..12.0] Y[-3.5..-3.5] Z[0.0..5.0]` | `STL` |
| `-Y` | `Y = -5.50` mm | `73.9` mm² | `X[-12.0..12.0] Y[-5.5..-5.5] Z[0.0..5.0]` | `STL` |
| `+Z` | `Z = 5.00` mm | `83.1` mm² | `X[-12.0..12.0] Y[-5.5..6.0] Z[5.0..5.0]` | `STL` |
| `-Z` | `Z = -0.00` mm | `83.1` mm² | `X[-12.0..12.0] Y[-5.5..6.0] Z[0.0..0.0]` | `STL` |

### 5.4 Major Angled Planar Faces (Chamfers, Gussets & Ramps)

| Center (X, Y, Z mm) | Unit Normal | Angle from Z | Area | Source |
|---|---|---|---|---|
| — | *(No large flat angled chamfers/gussets ≥ 18 mm²)* | — | — | `STL` |

## 6. Reference Photos

- [`references/photos/tech2c_original/left_motor.jpg`](../../references/photos/tech2c_original/left_motor.jpg)

## 7. Suggested SolidCraft Modelling Order & Editable Parameters

### Modelling Order
1. Rounded plate (`24.0 × 11.45 × 5.0 mm`) with `2× Ø3.0 mm` holes (`19.0 mm` pitch) + small retaining rim.

### Recommended Editable Parameters (for Parametric Rebuild / Web Configurator)
- `switch_pitch` (`19.00 mm`)

## 8. Critical Fits, Print Orientation & Open Questions

- **Critical fits:** Low priority — superseded by `EndStopNano_8mm`.
- **Print orientation:** Flat on bed.
- **Open questions:**
- Low priority.

## 9. Acceptance Checks (Target Rebuild vs. Source STL)

| Check | Target Value | Allowed Tolerance |
|---|---|---|
| Bounding box (`ΔX × ΔY × ΔZ`) | `24.00 × 11.45 × 5.00 mm` | `±0.05 mm` per axis |
| Volume | `387.2 mm³` | `±1.0%` (`383.3..391.1 mm³`) |
| Primary holes / bores | `Y` (-9.50, 2.50) Ø3.00, `Y` (9.50, 2.50) Ø3.00 | Center `±0.05 mm`, Ø `±0.05 mm` |
| Max surface deviation vs. STL | `original/tech2c/stl/Y_EndStop.stl` | **`≤ 0.10 mm`** (95th pct `≤ 0.05 mm`; excl. intentional bug-fixes like non-manifold repair) |
| Watertightness | Single closed solid | `closed = true`, `0` non-manifold edges |

*Self-test note:* Primary envelope, plane heights, bore diameters, centers, and cross-section profile are fully specified across Sections 3–5 and both embedded images. Minor decorative corner radii `< 1.5 mm` not flagged in §5.2 should be matched visually against the Top/Front/Side drawings (`images/Y_EndStop_drawing.png`) and verified by the `≤ 0.10 mm` surface-deviation check.
