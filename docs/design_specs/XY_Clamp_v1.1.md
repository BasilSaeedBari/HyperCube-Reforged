# XY-005 — `XY_Clamp_v1.1` Design Spec

> **Status / Qty:** `2 (active)` | **Source STL:** `original/tech2c/stl/XY_Clamp_v1.1.stl` | **Existing `.sc` counterpart:** `cad/as_built/printed_parts/XY_Clamp_v1.1.sc` | **Tag baseline:** `STL` (measured by `Vernier` via `trimesh`)

---

## 1. Purpose, Location & Mating Hardware

- **Purpose:** Clamps the `LM8LUU` (`8×15×45 mm`) Y-axis linear bearing inside the `XY_Joiner_8mm_v1.1` cradle using `4× M3` screws.
- **Location in printer:** Bottom clamping half mated under each `XY_Joiner_8mm_v1.1`.
- **Mating parts & hardware:**
- `XY_Joiner_8mm_v1.1` (`4× M3`, `Ø3.3 mm`)
- `HW-LM8LUU` (`Ø15.45 mm` cradle)
- **Inferred / unconfirmed details:** Confirmed olive green in `9.29.15 PM.jpeg`.

## 2. Source Metadata & Coordinate Frame

| Field | Value | Source |
|---|---|---|
| Source file | `original/tech2c/stl/XY_Clamp_v1.1.stl` | `STL` |
| SHA-256 | `a8ef29d36b7f0d4801780f43accf244d73fc6b86aa5423d5456ce357a664c120` | `STL` |
| Licence | unknown — verify upstream Tech2C (Thingiverse 1752766) | `DIM` |
| Units | `mm` (verified vs. standard fasteners / rods / 2020) | `STD`/`STL` |
| Origin | `[0, 0, 0]` = native STL coordinate origin (bbox min `[-20.00, -14.50, 0.00]` mm) | `STL` |
| Axes | Right-handed (`+X`, `+Y`, `+Z` as stored in STL; print bed rests at `Z = 0.00 mm`) | `STL` |
| Converted-mesh `.sc` | `cad/as_built/printed_parts/XY_Clamp_v1.1.sc` (`0` user parameters if converted mesh) | `CAD` |

## 3. Global Mesh Properties

| Property | Measured Value | Source |
|---|---|---|
| Bounding box min (`X, Y, Z`) | `[-20.00, -14.50, 0.00] mm` | `STL` |
| Bounding box max (`X, Y, Z`) | `[20.00, 14.50, 10.00] mm` | `STL` |
| Extents (`ΔX × ΔY × ΔZ`) | **`40.00 × 29.00 × 10.00 mm`** | `STL` |
| Volume | **`6,703.4 mm³`** (`6.70 cm³`) | `STL` |
| Surface area | `3,942.8 mm²` | `STL` |
| Center of mass | `[0.00, -0.00, 5.67] mm` | `STL` |
| Triangles / vertices | `3,712` tris / `1,850` verts | `STL` |
| Shells / Euler | `1` shell(s) / Euler `-6` | `STL` |
| Watertight / non-manifold edges | **`True`** / `0` non-manifold edges | `STL` |

## 4. Dimensioned Drawings & Isometric Views

![Dimensioned Top, Front, Side and Section A-A drawing of XY_Clamp_v1.1](images/XY_Clamp_v1.1_drawing.png)

![Solid shaded dual-angle isometric views of XY_Clamp_v1.1](images/XY_Clamp_v1.1_iso.png)

## 5. Measured Features (Every Detected Loop, Cradle, Wall & Chamfer)

### 5.1 Holes, Hex Nut Traps & Slots / Pockets (Dense Orthogonal Slicing)

| ID | Type | Axis | Center (mm) | Measured Size | Depth & Span (mm) | Thru/Blind | Likely Design Intent (Tag) | Source |
|---|---|---|---|---|---|---|---|---|
| `F1` | Circular hole/bore | `Z` | X=`-15.25`, Y=`-11.25` | Ø`3.30` mm | `6.52` (`0.49..7.01`) | Blind / internal | M3 clearance (3.2–3.4 mm) (`STD`) | `STL` |
| `F2` | Circular hole/bore | `Z` | X=`-15.25`, Y=`11.25` | Ø`3.30` mm | `6.52` (`0.49..7.01`) | Blind / internal | M3 clearance (3.2–3.4 mm) (`STD`) | `STL` |
| `F3` | Circular hole/bore | `Z` | X=`15.25`, Y=`-11.25` | Ø`3.30` mm | `6.52` (`0.49..7.01`) | Blind / internal | M3 clearance (3.2–3.4 mm) (`STD`) | `STL` |
| `F4` | Circular hole/bore | `Z` | X=`15.25`, Y=`11.25` | Ø`3.30` mm | `6.52` (`0.49..7.01`) | Blind / internal | M3 clearance (3.2–3.4 mm) (`STD`) | `STL` |

### 5.2 Partial Cylindrical Cradles, Rod Seats & Large Fillets

| ID | Surface | Axis | Center (mm) | Measured Ø (R) | Axial Span (mm) | Coverage | Fit RMSE | Source |
|---|---|---|---|---|---|---|---|---|
| `C1` | Concave cradle/bore | `X` | Y=`0.00`, Z=`-0.00` | Ø`15.45` (`R=7.73`) | `40.00` (`-20.00..20.00`) | `79.5°` | `0.000` | `STL` |
| `C2` | Concave cradle/bore | `X` | Y=`-0.00`, Z=`-0.00` | Ø`15.45` (`R=7.73`) | `40.00` (`-20.00..20.00`) | `79.5°` | `0.000` | `STL` |

### 5.3 Major Axis-Aligned Planar Faces (Walls, Flanges & Steps)

| Facing | Plane Coordinate | Area | Bounding Span (mm) | Source |
|---|---|---|---|---|
| `+X` | `X = 20.00` mm | `108.5` mm² | `X[20.0..20.0] Y[-11.5..11.5] Z[0.5..10.0]` | `STL` |
| `+X` | `X = 11.00` mm | `42.0` mm² | `X[11.0..11.0] Y[-14.5..14.5] Z[7.0..10.0]` | `STL` |
| `-X` | `X = -20.00` mm | `108.5` mm² | `X[-20.0..-20.0] Y[-11.5..11.5] Z[0.5..10.0]` | `STL` |
| `-X` | `X = -11.00` mm | `42.0` mm² | `X[-11.0..-11.0] Y[-14.5..14.5] Z[7.0..10.0]` | `STL` |
| `+Y` | `Y = 14.50` mm | `287.0` mm² | `X[-17.0..17.0] Y[14.5..14.5] Z[0.5..10.0]` | `STL` |
| `+Y` | `Y = 7.50` mm | `54.0` mm² | `X[-20.0..20.0] Y[7.5..7.5] Z[7.0..10.0]` | `STL` |
| `-Y` | `Y = -14.50` mm | `287.0` mm² | `X[-17.0..17.0] Y[-14.5..-14.5] Z[0.5..10.0]` | `STL` |
| `-Y` | `Y = -7.50` mm | `54.0` mm² | `X[-20.0..20.0] Y[-7.5..-7.5] Z[7.0..10.0]` | `STL` |
| `+Z` | `Z = 10.00` mm | `908.0` mm² | `X[-20.0..20.0] Y[-14.5..14.5] Z[10.0..10.0]` | `STL` |
| `+Z` | `Z = 7.00` mm | `199.8` mm² | `X[-20.0..20.0] Y[-14.5..14.5] Z[7.0..7.0]` | `STL` |
| `-Z` | `Z = -0.00` mm | `384.4` mm² | `X[-19.5..19.5] Y[-14.0..14.0] Z[0.0..0.0]` | `STL` |
| `-Z` | `Z = 7.72` mm | `14.5` mm² | `X[-20.0..20.0] Y[-0.2..0.2] Z[7.7..7.7]` | `STL` |

### 5.4 Major Angled Planar Faces (Chamfers, Gussets & Ramps)

| Center (X, Y, Z mm) | Unit Normal | Angle from Z | Area | Source |
|---|---|---|---|---|
| `0.00, -1.53, 7.57` | `[0.0, 0.199, -0.98]` | `11.5°` | `36.4` mm² | `STL` |
| `0.00, 1.53, 7.57` | `[0.0, -0.199, -0.98]` | `11.5°` | `36.4` mm² | `STL` |
| `0.00, -3.09, 7.07` | `[0.0, 0.4, -0.916]` | `23.6°` | `36.4` mm² | `STL` |
| `0.00, 3.09, 7.07` | `[0.0, -0.4, -0.916]` | `23.6°` | `36.4` mm² | `STL` |
| `0.00, -4.65, 6.16` | `[0.0, 0.603, -0.798]` | `37.1°` | `36.4` mm² | `STL` |
| `0.00, 4.65, 6.16` | `[0.0, -0.603, -0.798]` | `37.1°` | `36.4` mm² | `STL` |
| `0.00, 5.47, 5.44` | `[0.0, -0.709, -0.705]` | `45.2°` | `36.4` mm² | `STL` |
| `0.00, -5.47, 5.44` | `[0.0, 0.709, -0.705]` | `45.2°` | `36.4` mm² | `STL` |

## 6. Reference Photos

- [`references/photos/my_printer/WhatsApp Image 2026-12-29 at 9.29.15 PM.jpeg`](../../references/photos/my_printer/WhatsApp%20Image%202026-12-29%20at%209.29.15%20PM.jpeg)
- [`references/photos/tech2c_original/Left_XY_Joiner_rear.jpg`](../../references/photos/tech2c_original/Left_XY_Joiner_rear.jpg)

## 7. Suggested SolidCraft Modelling Order & Editable Parameters

### Modelling Order
1. Rectangular block (`40.0 × 29.0 × 10.0 mm`) with `Ø15.45 mm` semicylindrical bearing cradle and `4× Ø3.3 mm` through holes + nut traps matching `XY_Joiner`.

### Recommended Editable Parameters (for Parametric Rebuild / Web Configurator)
- `y_bearing_od` (`15.45 mm`)
- `clamp_pitch_x/y` (matches `XY_Joiner`)
- `clamp_h` (`10.00 mm`)

## 8. Critical Fits, Print Orientation & Open Questions

- **Critical fits:** Must stay 100% bolt-pattern-locked to `XY_Joiner_8mm_v1.1` (`4× M3`).
- **Print orientation:** Flat bottom face (`Z = 0`) on bed; no supports.
- **Open questions:**
- Verify whether `40 mm` length clamping `45 mm` `LM8LUU` leaves `2.5 mm` overhang per end (confirmed intentional in `HyperCube_AsBuilt.sc`).

## 9. Acceptance Checks (Target Rebuild vs. Source STL)

| Check | Target Value | Allowed Tolerance |
|---|---|---|
| Bounding box (`ΔX × ΔY × ΔZ`) | `40.00 × 29.00 × 10.00 mm` | `±0.05 mm` per axis |
| Volume | `6,703.4 mm³` | `±1.0%` (`6,636.4..6,770.4 mm³`) |
| Primary holes / bores | `Z` (-15.25, -11.25) Ø3.30, `Z` (-15.25, 11.25) Ø3.30, `Z` (15.25, -11.25) Ø3.30, `Z` (15.25, 11.25) Ø3.30 | Center `±0.05 mm`, Ø `±0.05 mm` |
| Max surface deviation vs. STL | `original/tech2c/stl/XY_Clamp_v1.1.stl` | **`≤ 0.10 mm`** (95th pct `≤ 0.05 mm`; excl. intentional bug-fixes like non-manifold repair) |
| Watertightness | Single closed solid | `closed = true`, `0` non-manifold edges |

*Self-test note:* Primary envelope, plane heights, bore diameters, centers, and cross-section profile are fully specified across Sections 3–5 and both embedded images. Minor decorative corner radii `< 1.5 mm` not flagged in §5.2 should be matched visually against the Top/Front/Side drawings (`images/XY_Clamp_v1.1_drawing.png`) and verified by the `≤ 0.10 mm` surface-deviation check.
