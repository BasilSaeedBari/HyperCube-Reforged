# HE-007 — `Bowden_Knob` Design Spec

> **Status / Qty:** `0 (legacy superseded, mesh-only)` | **Source STL:** `original/tech2c/stl/Bowden_Knob.stl` | **Existing `.sc` counterpart:** `*(none — mesh-only)*` | **Tag baseline:** `STL` (measured by `Vernier` via `trimesh`)

---

## 1. Purpose, Location & Mating Hardware

- **Purpose:** Knurled thumb knob capturing an `M3` hex nut (`6.50 mm` pocket).
- **Location in printer:** Thumb wheel for `Bowden_Motor_v1.1` tension screw.
- **Mating parts & hardware:**
- `M3` bolt + hex nut
- **Inferred / unconfirmed details:** Legacy reference only; user uses metal MK8 extruder.

## 2. Source Metadata & Coordinate Frame

| Field | Value | Source |
|---|---|---|
| Source file | `original/tech2c/stl/Bowden_Knob.stl` | `STL` |
| SHA-256 | `2d17665210ef4cb544b295881738d0f5bab5b32b493096c9d1ec74186f516f93` | `STL` |
| Licence | unknown — verify upstream Tech2C (Thingiverse 1752766) | `DIM` |
| Units | `mm` (verified vs. standard fasteners / rods / 2020) | `STD`/`STL` |
| Origin | `[0, 0, 0]` = native STL coordinate origin (bbox min `[70.54, 32.75, 0.00]` mm) | `STL` |
| Axes | Right-handed (`+X`, `+Y`, `+Z` as stored in STL; print bed rests at `Z = 0.00 mm`) | `STL` |
| Converted-mesh `.sc` | `*(none — mesh-only)*` (`0` user parameters if converted mesh) | `CAD` |

## 3. Global Mesh Properties

| Property | Measured Value | Source |
|---|---|---|
| Bounding box min (`X, Y, Z`) | `[70.54, 32.75, 0.00] mm` | `STL` |
| Bounding box max (`X, Y, Z`) | `[85.51, 47.72, 9.00] mm` | `STL` |
| Extents (`ΔX × ΔY × ΔZ`) | **`14.97 × 14.97 × 9.00 mm`** | `STL` |
| Volume | **`979.5 mm³`** (`0.98 cm³`) | `STL` |
| Surface area | `865.3 mm²` | `STL` |
| Center of mass | `[78.02, 40.24, 3.70] mm` | `STL` |
| Triangles / vertices | `3,208` tris / `1,604` verts | `STL` |
| Shells / Euler | `1` shell(s) / Euler `0` | `STL` |
| Watertight / non-manifold edges | **`True`** / `0` non-manifold edges | `STL` |

## 4. Dimensioned Drawings & Isometric Views

![Dimensioned Top, Front, Side and Section A-A drawing of Bowden_Knob](images/Bowden_Knob_drawing.png)

![Solid shaded dual-angle isometric views of Bowden_Knob](images/Bowden_Knob_iso.png)

## 5. Measured Features (Every Detected Loop, Cradle, Wall & Chamfer)

### 5.1 Holes, Hex Nut Traps & Slots / Pockets (Dense Orthogonal Slicing)

| ID | Type | Axis | Center (mm) | Measured Size | Depth & Span (mm) | Thru/Blind | Likely Design Intent (Tag) | Source |
|---|---|---|---|---|---|---|---|---|
| `F1` | Circular hole/bore | `Z` | X=`78.02`, Y=`40.24` | Ø`6.50` mm | `4.82` (`0.44..5.25`) | Blind / internal | M3 SHCS head / M3 nut pocket / 6 mm boss (`EST`) | `STL` |
| `F2` | Circular hole/bore | `Z` | X=`78.02`, Y=`40.24` | Ø`3.30` mm | `0.60` (`6.01..6.61`) | Blind / internal | M3 clearance (3.2–3.4 mm) (`STD`) | `STL` |
| `F3` | Slot / pocket / inner loop | `Z` | X=`78.02`, Y=`40.24` | `6.24 × 5.40` mm | `0.45` (`6.61..7.06`) | Blind / internal | M5 clearance (5.3–5.5 mm) (`STD`) | `STL` |
| `F4` | Hex nut trap / pocket | `Z` | X=`78.02`, Y=`40.24` | `5.40` AF (Ø`6.24` circum.) | `1.50` (`7.06..8.56`) | Blind / internal | M3 hex nut trap (5.5 mm AF + clearance) (`STD`) | `STL` |
| `F5` | Slot / pocket / inner loop | `Z` | X=`78.02`, Y=`40.24` | `6.24 × 5.40` mm | `0.44` (`8.56..9.00`) | Blind / internal | M5 clearance (5.3–5.5 mm) (`STD`) | `STL` |

### Concentric Stepped Feature Stacks

- Axis `Z` at X=`78.02`, Y=`40.24`: circle `6.50` (`0.44..5.25`, d=`4.82`) → circle `3.30` (`6.01..6.61`, d=`0.60`) → hex `5.40` (`7.06..8.56`, d=`1.50`)

### 5.2 Partial Cylindrical Cradles, Rod Seats & Large Fillets

| ID | Surface | Axis | Center (mm) | Measured Ø (R) | Axial Span (mm) | Coverage | Fit RMSE | Source |
|---|---|---|---|---|---|---|---|---|
| — | *(None detected above threshold ≥ 60° concave / ≥ 90° convex)* | — | — | — | — | — | — | `STL` |

### 5.3 Major Axis-Aligned Planar Faces (Walls, Flanges & Steps)

| Facing | Plane Coordinate | Area | Bounding Span (mm) | Source |
|---|---|---|---|---|
| `+Z` | `Z = 6.00` mm | `83.0` mm² | `X[71.0..85.0] Y[33.2..47.2] Z[6.0..6.0]` | `STL` |
| `+Z` | `Z = 9.00` mm | `45.6` mm² | `X[73.3..82.8] Y[35.5..45.0] Z[9.0..9.0]` | `STL` |
| `+Z` | `Z = 6.60` mm | `16.7` mm² | `X[74.9..81.1] Y[37.5..42.9] Z[6.6..6.6]` | `STL` |
| `-Z` | `Z = -0.00` mm | `109.7` mm² | `X[71.0..85.0] Y[33.2..47.2] Z[0.0..0.0]` | `STL` |

### 5.4 Major Angled Planar Faces (Chamfers, Gussets & Ramps)

| Center (X, Y, Z mm) | Unit Normal | Angle from Z | Area | Source |
|---|---|---|---|---|
| — | *(No large flat angled chamfers/gussets ≥ 18 mm²)* | — | — | `STL` |

## 6. Reference Photos

- [`references/photos/tech2c_original/bowden_drive.jpg`](../../references/photos/tech2c_original/bowden_drive.jpg)

## 7. Suggested SolidCraft Modelling Order & Editable Parameters

### Modelling Order
1. Cylinder `Ø14.97 × 9.0 mm` with circular grip flutes, `Ø3.3 mm` through bore, and `M3` hex nut trap.

### Recommended Editable Parameters (for Parametric Rebuild / Web Configurator)
- `knob_od` (`15.0 mm`)
- `nut_af` (`5.6 mm` M3)

## 8. Critical Fits, Print Orientation & Open Questions

- **Critical fits:** Standard M3 press-fit hex nut trap.
- **Print orientation:** Flat bottom on bed.
- **Open questions:**
- Low priority.

## 9. Acceptance Checks (Target Rebuild vs. Source STL)

| Check | Target Value | Allowed Tolerance |
|---|---|---|
| Bounding box (`ΔX × ΔY × ΔZ`) | `14.97 × 14.97 × 9.00 mm` | `±0.05 mm` per axis |
| Volume | `979.5 mm³` | `±1.0%` (`969.7..989.3 mm³`) |
| Primary holes / bores | `Z` (78.02, 40.24) Ø6.50, `Z` (78.02, 40.24) Ø3.30 | Center `±0.05 mm`, Ø `±0.05 mm` |
| Max surface deviation vs. STL | `original/tech2c/stl/Bowden_Knob.stl` | **`≤ 0.10 mm`** (95th pct `≤ 0.05 mm`; excl. intentional bug-fixes like non-manifold repair) |
| Watertightness | Single closed solid | `closed = true`, `0` non-manifold edges |

*Self-test note:* Primary envelope, plane heights, bore diameters, centers, and cross-section profile are fully specified across Sections 3–5 and both embedded images. Minor decorative corner radii `< 1.5 mm` not flagged in §5.2 should be matched visually against the Top/Front/Side drawings (`images/Bowden_Knob_drawing.png`) and verified by the `≤ 0.10 mm` surface-deviation check.
