# HE-003 — `E3D_sensor_mount_v1.2` Design Spec

> **Status / Qty:** `0 (optional / not installed, mesh-only)` | **Source STL:** `original/tech2c/stl/E3D_sensor_mount_v1.2.stl` | **Existing `.sc` counterpart:** `*(none — mesh-only)*` | **Tag baseline:** `STL` (measured by `Vernier` via `trimesh`)

---

## 1. Purpose, Location & Mating Hardware

- **Purpose:** Holds an `M12` inductive bed-leveling sensor (`LJ12A3-4-Z/BX`, `12.30 mm` bore) next to the E3D V6 hotend.
- **Location in printer:** Lower tabs of `E3D_mount_v1.1` (optional inductive probe).
- **Mating parts & hardware:**
- `E3D_mount_v1.1` (`2× M3` tabs)
- `M12` inductive probe (`12.30 mm` bore)
- **Inferred / unconfirmed details:** **Not installed** on user's printer (`9.29.24 PM.jpeg`). `Configuration.h` lists `NOZZLE_TO_PROBE_OFFSET { 25, 8, 0 }`.

## 2. Source Metadata & Coordinate Frame

| Field | Value | Source |
|---|---|---|
| Source file | `original/tech2c/stl/E3D_sensor_mount_v1.2.stl` | `STL` |
| SHA-256 | `c0c6656d2de3adf8dc13ed7e2e40c15099e664858631748d557b7f94c2cfc3b7` | `STL` |
| Licence | unknown — verify upstream Tech2C (Thingiverse 1752766) | `DIM` |
| Units | `mm` (verified vs. standard fasteners / rods / 2020) | `STD`/`STL` |
| Origin | `[0, 0, 0]` = native STL coordinate origin (bbox min `[-8.02, -8.15, 0.00]` mm) | `STL` |
| Axes | Right-handed (`+X`, `+Y`, `+Z` as stored in STL; print bed rests at `Z = 0.00 mm`) | `STL` |
| Converted-mesh `.sc` | `*(none — mesh-only)*` (`0` user parameters if converted mesh) | `CAD` |

## 3. Global Mesh Properties

| Property | Measured Value | Source |
|---|---|---|
| Bounding box min (`X, Y, Z`) | `[-8.02, -8.15, 0.00] mm` | `STL` |
| Bounding box max (`X, Y, Z`) | `[8.15, 23.00, 13.00] mm` | `STL` |
| Extents (`ΔX × ΔY × ΔZ`) | **`16.16 × 31.15 × 13.00 mm`** | `STL` |
| Volume | **`2,402.6 mm³`** (`2.40 cm³`) | `STL` |
| Surface area | `2,004.6 mm²` | `STL` |
| Center of mass | `[-2.06, 7.06, 6.53] mm` | `STL` |
| Triangles / vertices | `4,326` tris / `2,159` verts | `STL` |
| Shells / Euler | `1` shell(s) / Euler `-4` | `STL` |
| Watertight / non-manifold edges | **`True`** / `0` non-manifold edges | `STL` |

## 4. Dimensioned Drawings & Isometric Views

![Dimensioned Top, Front, Side and Section A-A drawing of E3D_sensor_mount_v1.2](images/E3D_sensor_mount_v1.2_drawing.png)

![Solid shaded dual-angle isometric views of E3D_sensor_mount_v1.2](images/E3D_sensor_mount_v1.2_iso.png)

## 5. Measured Features (Every Detected Loop, Cradle, Wall & Chamfer)

### 5.1 Holes, Hex Nut Traps & Slots / Pockets (Dense Orthogonal Slicing)

| ID | Type | Axis | Center (mm) | Measured Size | Depth & Span (mm) | Thru/Blind | Likely Design Intent (Tag) | Source |
|---|---|---|---|---|---|---|---|---|
| `F1` | Circular hole/bore | `X` | Y=`19.25`, Z=`3.00` | Ø`3.30` mm | `5.06` (`-5.51..-0.44`) | Blind / internal | M3 clearance (3.2–3.4 mm) (`STD`) | `STL` |
| `F2` | Circular hole/bore | `X` | Y=`19.25`, Z=`10.35` | Ø`3.30` mm | `5.06` (`-5.51..-0.44`) | Blind / internal | M3 clearance (3.2–3.4 mm) (`STD`) | `STL` |
| `F3` | Circular hole/bore | `Z` | X=`-0.00`, Y=`-0.00` | Ø`12.30` mm | `12.59` (`0.41..13.00`) | Blind / internal | Ø12 mm smooth rod / probe bore (+clearance) (`STD`) | `STL` |

### 5.2 Partial Cylindrical Cradles, Rod Seats & Large Fillets

| ID | Surface | Axis | Center (mm) | Measured Ø (R) | Axial Span (mm) | Coverage | Fit RMSE | Source |
|---|---|---|---|---|---|---|---|---|
| `C1` | Concave cradle/bore | `Z` | X=`-0.00`, Y=`-0.00` | Ø`12.30` (`R=6.15`) | `12.50` (`0.50..13.00`) | `78.7°` | `0.000` | `STL` |
| `C2` | Concave cradle/bore | `Z` | X=`0.00`, Y=`-0.00` | Ø`12.30` (`R=6.15`) | `12.50` (`0.50..13.00`) | `78.7°` | `0.000` | `STL` |
| `C3` | Concave cradle/bore | `Z` | X=`-0.00`, Y=`0.00` | Ø`12.30` (`R=6.15`) | `12.50` (`0.50..13.00`) | `78.7°` | `0.000` | `STL` |
| `C4` | Concave cradle/bore | `Z` | X=`0.00`, Y=`0.00` | Ø`12.30` (`R=6.15`) | `12.50` (`0.50..13.00`) | `78.7°` | `0.000` | `STL` |

### 5.3 Major Axis-Aligned Planar Faces (Walls, Flanges & Steps)

| Facing | Plane Coordinate | Area | Bounding Span (mm) | Source |
|---|---|---|---|---|
| `+X` | `X = -0.50` mm | `156.8` mm² | `X[-0.5..-0.5] Y[9.1..23.0] Z[0.5..13.0]` | `STL` |
| `-X` | `X = -7.67` mm | `109.3` mm² | `X[-8.0..-7.5] Y[-1.5..16.0] Z[0.5..13.0]` | `STL` |
| `-X` | `X = -7.84` mm | `109.3` mm² | `X[-8.0..-7.5] Y[-1.5..16.0] Z[0.5..13.0]` | `STL` |
| `-X` | `X = -5.50` mm | `70.4` mm² | `X[-5.5..-5.5] Y[16.0..23.0] Z[0.5..13.0]` | `STL` |
| `+Y` | `Y = 23.00` mm | `62.5` mm² | `X[-5.5..-0.5] Y[23.0..23.0] Z[0.5..13.0]` | `STL` |
| `+Y` | `Y = 16.00` mm | `25.0` mm² | `X[-7.5..-5.5] Y[16.0..16.0] Z[0.5..13.0]` | `STL` |
| `+Z` | `Z = 13.00` mm | `192.6` mm² | `X[-8.0..8.2] Y[-8.2..23.0] Z[13.0..13.0]` | `STL` |
| `-Z` | `Z = -0.00` mm | `131.7` mm² | `X[-7.5..7.7] Y[-7.7..22.5] Z[0.0..0.0]` | `STL` |

### 5.4 Major Angled Planar Faces (Chamfers, Gussets & Ramps)

| Center (X, Y, Z mm) | Unit Normal | Angle from Z | Area | Source |
|---|---|---|---|---|
| — | *(No large flat angled chamfers/gussets ≥ 18 mm²)* | — | — | `STL` |

## 6. Reference Photos

- [`references/photos/tech2c_original/sensor.png`](../../references/photos/tech2c_original/sensor.png)

## 7. Suggested SolidCraft Modelling Order & Editable Parameters

### Modelling Order
1. Mounting tab (`2× Ø3.0 mm` holes) bridged to split `M12` probe collar (`Ø12.30 mm` bore).

### Recommended Editable Parameters (for Parametric Rebuild / Web Configurator)
- `probe_d` (`12.30 mm` — adapt for BLTouch/Klicky/DIY probe retrofit!)
- `probe_offset_x/y`

## 8. Critical Fits, Print Orientation & Open Questions

- **Critical fits:** Future retrofit target for low-cost DIY BLTouch-style probe!
- **Print orientation:** Flat bottom on bed; no supports.
- **Open questions:**
- Define standardized swappable probe interface in the upcoming probe retrofit.

## 9. Acceptance Checks (Target Rebuild vs. Source STL)

| Check | Target Value | Allowed Tolerance |
|---|---|---|
| Bounding box (`ΔX × ΔY × ΔZ`) | `16.16 × 31.15 × 13.00 mm` | `±0.05 mm` per axis |
| Volume | `2,402.6 mm³` | `±1.0%` (`2,378.6..2,426.6 mm³`) |
| Primary holes / bores | `X` (19.25, 3.00) Ø3.30, `X` (19.25, 10.35) Ø3.30, `Z` (-0.00, -0.00) Ø12.30 | Center `±0.05 mm`, Ø `±0.05 mm` |
| Max surface deviation vs. STL | `original/tech2c/stl/E3D_sensor_mount_v1.2.stl` | **`≤ 0.10 mm`** (95th pct `≤ 0.05 mm`; excl. intentional bug-fixes like non-manifold repair) |
| Watertightness | Single closed solid | `closed = true`, `0` non-manifold edges |

*Self-test note:* Primary envelope, plane heights, bore diameters, centers, and cross-section profile are fully specified across Sections 3–5 and both embedded images. Minor decorative corner radii `< 1.5 mm` not flagged in §5.2 should be matched visually against the Top/Front/Side drawings (`images/E3D_sensor_mount_v1.2_drawing.png`) and verified by the `≤ 0.10 mm` surface-deviation check.
