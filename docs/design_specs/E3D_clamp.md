# HE-002 — `E3D_clamp` Design Spec

> **Status / Qty:** `1 (active)` | **Source STL:** `original/tech2c/stl/E3D_clamp.stl` | **Existing `.sc` counterpart:** `cad/as_built/printed_parts/E3D_clamp.sc` | **Tag baseline:** `STL` (measured by `Vernier` via `trimesh`)

---

## 1. Purpose, Location & Mating Hardware

- **Purpose:** Two-bolt mating cap clamping the E3D V6 hotend groove collar tightly against `E3D_mount_v1.1`.
- **Location in printer:** Front of `E3D_mount_v1.1`, capturing the E3D V6 heatsink groove.
- **Mating parts & hardware:**
- `E3D_mount_v1.1` (`2× M3×16`, `26.00 mm` pitch)
- `E3D V6` groove collar (`Ø16.2 / Ø12.2 mm`)
- **Inferred / unconfirmed details:** Confirmed white part with 2 visible SHCS bolts in `9.29.24 PM.jpeg`.

## 2. Source Metadata & Coordinate Frame

| Field | Value | Source |
|---|---|---|
| Source file | `original/tech2c/stl/E3D_clamp.stl` | `STL` |
| SHA-256 | `1719a1fa3e6d7e743f3d0d096e73d162615aa75122e830afb27e364e6727617f` | `STL` |
| Licence | unknown — verify upstream Tech2C (Thingiverse 1752766) | `DIM` |
| Units | `mm` (verified vs. standard fasteners / rods / 2020) | `STD`/`STL` |
| Origin | `[0, 0, 0]` = native STL coordinate origin (bbox min `[-19.00, -6.00, 0.00]` mm) | `STL` |
| Axes | Right-handed (`+X`, `+Y`, `+Z` as stored in STL; print bed rests at `Z = 0.00 mm`) | `STL` |
| Converted-mesh `.sc` | `cad/as_built/printed_parts/E3D_clamp.sc` (`0` user parameters if converted mesh) | `CAD` |

## 3. Global Mesh Properties

| Property | Measured Value | Source |
|---|---|---|
| Bounding box min (`X, Y, Z`) | `[-19.00, -6.00, 0.00] mm` | `STL` |
| Bounding box max (`X, Y, Z`) | `[19.00, 6.00, 11.75] mm` | `STL` |
| Extents (`ΔX × ΔY × ΔZ`) | **`38.00 × 12.00 × 11.75 mm`** | `STL` |
| Volume | **`3,934.4 mm³`** (`3.93 cm³`) | `STL` |
| Surface area | `2,223.7 mm²` | `STL` |
| Center of mass | `[-0.00, -0.03, 5.42] mm` | `STL` |
| Triangles / vertices | `5,420` tris / `2,708` verts | `STL` |
| Shells / Euler | `1` shell(s) / Euler `-2` | `STL` |
| Watertight / non-manifold edges | **`True`** / `0` non-manifold edges | `STL` |

## 4. Dimensioned Drawings & Isometric Views

![Dimensioned Top, Front, Side and Section A-A drawing of E3D_clamp](images/E3D_clamp_drawing.png)

![Solid shaded dual-angle isometric views of E3D_clamp](images/E3D_clamp_iso.png)

## 5. Measured Features (Every Detected Loop, Cradle, Wall & Chamfer)

### 5.1 Holes, Hex Nut Traps & Slots / Pockets (Dense Orthogonal Slicing)

| ID | Type | Axis | Center (mm) | Measured Size | Depth & Span (mm) | Thru/Blind | Likely Design Intent (Tag) | Source |
|---|---|---|---|---|---|---|---|---|
| `F1` | Circular hole/bore | `Z` | X=`-13.00`, Y=`-0.00` | Ø`6.50` mm | `2.95` (`0.37..3.32`) | Blind / internal | M3 SHCS head / M3 nut pocket / 6 mm boss (`EST`) | `STL` |
| `F2` | Circular hole/bore | `Z` | X=`-13.00`, Y=`0.00` | Ø`3.00` mm | `6.86` (`4.89..11.75`) | Blind / internal | M3 self-tap / snug clearance (`EST`) | `STL` |
| `F3` | Circular hole/bore | `Z` | X=`13.00`, Y=`-0.00` | Ø`6.50` mm | `2.95` (`0.37..3.32`) | Blind / internal | M3 SHCS head / M3 nut pocket / 6 mm boss (`EST`) | `STL` |
| `F4` | Circular hole/bore | `Z` | X=`13.00`, Y=`-0.00` | Ø`3.00` mm | `6.86` (`4.89..11.75`) | Blind / internal | M3 self-tap / snug clearance (`EST`) | `STL` |

### Concentric Stepped Feature Stacks

- Axis `Z` at X=`-13.00`, Y=`0.00`: circle `6.50` (`0.37..3.32`, d=`2.95`) → circle `3.00` (`4.89..11.75`, d=`6.86`)
- Axis `Z` at X=`13.00`, Y=`0.00`: circle `6.50` (`0.37..3.32`, d=`2.95`) → circle `3.00` (`4.89..11.75`, d=`6.86`)

### 5.2 Partial Cylindrical Cradles, Rod Seats & Large Fillets

| ID | Surface | Axis | Center (mm) | Measured Ø (R) | Axial Span (mm) | Coverage | Fit RMSE | Source |
|---|---|---|---|---|---|---|---|---|
| `C1` | Concave cradle/bore | `Y` | X=`0.00`, Z=`12.00` | Ø`16.20` (`R=8.10`) | `4.00` (`2.00..6.00`) | `80.0°` | `0.000` | `STL` |
| `C2` | Concave cradle/bore | `Y` | X=`-0.00`, Z=`12.00` | Ø`16.20` (`R=8.10`) | `4.00` (`2.00..6.00`) | `80.0°` | `0.000` | `STL` |
| `C3` | Concave cradle/bore | `Y` | X=`0.00`, Z=`12.00` | Ø`12.20` (`R=6.10`) | `5.00` (`-3.00..2.00`) | `79.4°` | `0.000` | `STL` |
| `C4` | Concave cradle/bore | `Y` | X=`-0.00`, Z=`12.00` | Ø`12.20` (`R=6.10`) | `5.00` (`-3.00..2.00`) | `79.4°` | `0.000` | `STL` |
| `C5` | Concave cradle/bore | `Y` | X=`0.00`, Z=`12.00` | Ø`16.20` (`R=8.10`) | `3.00` (`-6.00..-3.00`) | `80.0°` | `0.000` | `STL` |
| `C6` | Concave cradle/bore | `Y` | X=`-0.00`, Z=`12.00` | Ø`16.20` (`R=8.10`) | `3.00` (`-6.00..-3.00`) | `80.0°` | `0.000` | `STL` |

### 5.3 Major Axis-Aligned Planar Faces (Walls, Flanges & Steps)

| Facing | Plane Coordinate | Area | Bounding Span (mm) | Source |
|---|---|---|---|---|
| `+X` | `X = 19.00` mm | `82.6` mm² | `X[19.0..19.0] Y[-3.7..3.7] Z[0.5..11.8]` | `STL` |
| `-X` | `X = -19.00` mm | `82.6` mm² | `X[-19.0..-19.0] Y[-3.7..3.7] Z[0.5..11.8]` | `STL` |
| `+Y` | `Y = 6.00` mm | `276.1` mm² | `X[-16.7..16.7] Y[6.0..6.0] Z[0.5..11.8]` | `STL` |
| `+Y` | `Y = 2.00` mm | `43.6` mm² | `X[-8.1..8.1] Y[2.0..2.0] Z[3.9..11.8]` | `STL` |
| `-Y` | `Y = -6.00` mm | `276.1` mm² | `X[-16.7..16.7] Y[-6.0..-6.0] Z[0.5..11.8]` | `STL` |
| `-Y` | `Y = -3.00` mm | `43.6` mm² | `X[-8.1..8.1] Y[-3.0..-3.0] Z[3.9..11.8]` | `STL` |
| `+Z` | `Z = 11.75` mm | `262.4` mm² | `X[-19.0..19.0] Y[-6.0..6.0] Z[11.8..11.8]` | `STL` |
| `-Z` | `Z = -0.00` mm | `315.4` mm² | `X[-18.5..18.5] Y[-5.5..5.5] Z[0.0..0.0]` | `STL` |

### 5.4 Major Angled Planar Faces (Chamfers, Gussets & Ramps)

| Center (X, Y, Z mm) | Unit Normal | Angle from Z | Area | Source |
|---|---|---|---|---|
| `0.00, -5.75, 0.25` | `[0.0, -0.707, -0.707]` | `45.0°` | `23.4` mm² | `STL` |
| `0.00, 5.75, 0.25` | `[0.0, 0.707, -0.707]` | `45.0°` | `23.4` mm² | `STL` |

## 6. Reference Photos

- [`references/photos/my_printer/WhatsApp Image 2026-12-29 at 9.29.24 PM.jpeg`](../../references/photos/my_printer/WhatsApp%20Image%202026-12-29%20at%209.29.24%20PM.jpeg)
- [`references/photos/tech2c_original/X_carriage_front.jpg`](../../references/photos/tech2c_original/X_carriage_front.jpg)

## 7. Suggested SolidCraft Modelling Order & Editable Parameters

### Modelling Order
1. Rectangular block (`38.0 × 12.0 × 11.75 mm`) with stepped semicylindrical groove (`Ø16.20 / Ø12.20 mm`) + `2× M3` bores (`26.00 mm` pitch) and front `Ø6.5 mm` hex/counterbore pockets.

### Recommended Editable Parameters (for Parametric Rebuild / Web Configurator)
- `groove_outer_d` (`16.20 mm`), `groove_neck_d` (`12.20 mm`)
- `bolt_pitch` (`26.00 mm`)

## 8. Critical Fits, Print Orientation & Open Questions

- **Critical fits:** `1.00 mm` gap between `E3D_clamp` and `E3D_mount_v1.1` provides positive clamping preload on the hotend collar.
- **Print orientation:** Flat back/bottom face on bed; no supports.
- **Open questions:**
- Verify exact clamp screw length (`M3×16` in assembly vs `M3×25` in older `Assembly.md`).

## 9. Acceptance Checks (Target Rebuild vs. Source STL)

| Check | Target Value | Allowed Tolerance |
|---|---|---|
| Bounding box (`ΔX × ΔY × ΔZ`) | `38.00 × 12.00 × 11.75 mm` | `±0.05 mm` per axis |
| Volume | `3,934.4 mm³` | `±1.0%` (`3,895.1..3,973.7 mm³`) |
| Primary holes / bores | `Z` (-13.00, -0.00) Ø6.50, `Z` (-13.00, 0.00) Ø3.00, `Z` (13.00, -0.00) Ø6.50, `Z` (13.00, -0.00) Ø3.00 | Center `±0.05 mm`, Ø `±0.05 mm` |
| Max surface deviation vs. STL | `original/tech2c/stl/E3D_clamp.stl` | **`≤ 0.10 mm`** (95th pct `≤ 0.05 mm`; excl. intentional bug-fixes like non-manifold repair) |
| Watertightness | Single closed solid | `closed = true`, `0` non-manifold edges |

*Self-test note:* Primary envelope, plane heights, bore diameters, centers, and cross-section profile are fully specified across Sections 3–5 and both embedded images. Minor decorative corner radii `< 1.5 mm` not flagged in §5.2 should be matched visually against the Top/Front/Side drawings (`images/E3D_clamp_drawing.png`) and verified by the `≤ 0.10 mm` surface-deviation check.
