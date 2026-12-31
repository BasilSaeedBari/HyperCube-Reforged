# XY-003 — `XY_Idler` Design Spec

> **Status / Qty:** `2 (active)` | **Source STL:** `original/tech2c/stl/XY_Idler.stl` | **Existing `.sc` counterpart:** `cad/as_built/printed_parts/XY_Idler.sc` | **Tag baseline:** `STL` (measured by `Vernier` via `trimesh`)

---

## 1. Purpose, Location & Mating Hardware

- **Purpose:** Holds two stacked pairs of flanged `F623ZZ` bearings (`4` bearings per mount, `8` total) redirecting the upper green and lower black CoreXY belts.
- **Location in printer:** Top rear-left & rear-right corners on inner faces of rear 2020 X-rail.
- **Mating parts & hardware:**
- `Rail_2020_X` top-rear (`2× M5×10` + T-nuts)
- `4× F623ZZ` flanged bearings (`3×10×4 mm`)
- `1× M3×30` axle bolt + nut
- **Inferred / unconfirmed details:** Confirmed olive green in `9.29.17 PM (2).jpeg` and `9.29.15 PM (1).jpeg`.

## 2. Source Metadata & Coordinate Frame

| Field | Value | Source |
|---|---|---|
| Source file | `original/tech2c/stl/XY_Idler.stl` | `STL` |
| SHA-256 | `479afc9940119d189713ea977361e72b633101b09c2fab9959576b80f02c4c5a` | `STL` |
| Licence | unknown — verify upstream Tech2C (Thingiverse 1752766) | `DIM` |
| Units | `mm` (verified vs. standard fasteners / rods / 2020) | `STD`/`STL` |
| Origin | `[0, 0, 0]` = native STL coordinate origin (bbox min `[-26.50, -34.50, -0.50]` mm) | `STL` |
| Axes | Right-handed (`+X`, `+Y`, `+Z` as stored in STL; print bed rests at `Z = -0.50 mm`) | `STL` |
| Converted-mesh `.sc` | `cad/as_built/printed_parts/XY_Idler.sc` (`0` user parameters if converted mesh) | `CAD` |

## 3. Global Mesh Properties

| Property | Measured Value | Source |
|---|---|---|
| Bounding box min (`X, Y, Z`) | `[-26.50, -34.50, -0.50] mm` | `STL` |
| Bounding box max (`X, Y, Z`) | `[-10.75, -6.50, 33.50] mm` | `STL` |
| Extents (`ΔX × ΔY × ΔZ`) | **`15.75 × 28.00 × 34.00 mm`** | `STL` |
| Volume | **`4,089.2 mm³`** (`4.09 cm³`) | `STL` |
| Surface area | `2,963.2 mm²` | `STL` |
| Center of mass | `[-21.84, -19.84, 16.50] mm` | `STL` |
| Triangles / vertices | `6,448` tris / `3,216` verts | `STL` |
| Shells / Euler | `1` shell(s) / Euler `-8` | `STL` |
| Watertight / non-manifold edges | **`True`** / `0` non-manifold edges | `STL` |

## 4. Dimensioned Drawings & Isometric Views

![Dimensioned Top, Front, Side and Section A-A drawing of XY_Idler](images/XY_Idler_drawing.png)

![Solid shaded dual-angle isometric views of XY_Idler](images/XY_Idler_iso.png)

## 5. Measured Features (Every Detected Loop, Cradle, Wall & Chamfer)

### 5.1 Holes, Hex Nut Traps & Slots / Pockets (Dense Orthogonal Slicing)

| ID | Type | Axis | Center (mm) | Measured Size | Depth & Span (mm) | Thru/Blind | Likely Design Intent (Tag) | Source |
|---|---|---|---|---|---|---|---|---|
| `F1` | Circular hole/bore | `X` | Y=`-16.50`, Z=`9.25` | Ø`5.30` mm | `4.58` (`-26.02..-21.43`) | Blind / internal | M5 clearance (5.3–5.5 mm) (`STD`) | `STL` |
| `F2` | Circular hole/bore | `X` | Y=`-16.50`, Z=`23.75` | Ø`5.30` mm | `4.58` (`-26.02..-21.43`) | Blind / internal | M5 clearance (5.3–5.5 mm) (`STD`) | `STL` |
| `F3` | Circular hole/bore | `Z` | X=`-15.25`, Y=`-30.00` | Ø`3.30` mm | `4.51` (`0.98..5.48`) | Blind / internal | M3 clearance (3.2–3.4 mm) (`STD`) | `STL` |

### 5.2 Partial Cylindrical Cradles, Rod Seats & Large Fillets

| ID | Surface | Axis | Center (mm) | Measured Ø (R) | Axial Span (mm) | Coverage | Fit RMSE | Source |
|---|---|---|---|---|---|---|---|---|
| — | *(None detected above threshold ≥ 60° concave / ≥ 90° convex)* | — | — | — | — | — | — | `STL` |

### 5.3 Major Axis-Aligned Planar Faces (Walls, Flanges & Steps)

| Facing | Plane Coordinate | Area | Bounding Span (mm) | Source |
|---|---|---|---|---|
| `+X` | `X = -21.50` mm | `440.2` mm² | `X[-21.5..-21.5] Y[-22.6..-6.5] Z[-0.5..33.5]` | `STL` |
| `-X` | `X = -26.50` mm | `468.5` mm² | `X[-26.5..-26.5] Y[-27.2..-7.0] Z[0.0..33.0]` | `STL` |
| `+Y` | `Y = -6.50` mm | `122.8` mm² | `X[-26.0..-21.5] Y[-6.5..-6.5] Z[2.9..30.1]` | `STL` |
| `-Y` | `Y = -21.50` mm | `81.0` mm² | `X[-26.0..-21.5] Y[-21.5..-21.5] Z[5.0..28.0]` | `STL` |
| `+Z` | `Z = 5.00` mm | `115.7` mm² | `X[-26.0..-10.8] Y[-34.5..-20.3] Z[5.0..5.0]` | `STL` |
| `+Z` | `Z = 19.00` mm | `115.7` mm² | `X[-26.0..-10.8] Y[-34.5..-20.3] Z[19.0..19.0]` | `STL` |
| `+Z` | `Z = 32.00` mm | `63.7` mm² | `X[-21.6..-10.8] Y[-34.5..-23.8] Z[32.0..32.0]` | `STL` |
| `-Z` | `Z = 28.00` mm | `115.7` mm² | `X[-26.0..-10.8] Y[-34.5..-20.3] Z[28.0..28.0]` | `STL` |
| `-Z` | `Z = 14.00` mm | `115.7` mm² | `X[-26.0..-10.8] Y[-34.5..-20.3] Z[14.0..14.0]` | `STL` |
| `-Z` | `Z = 1.00` mm | `62.5` mm² | `X[-21.5..-10.8] Y[-34.5..-23.9] Z[1.0..1.0]` | `STL` |

### 5.4 Major Angled Planar Faces (Chamfers, Gussets & Ramps)

| Center (X, Y, Z mm) | Unit Normal | Angle from Z | Area | Source |
|---|---|---|---|---|
| `-16.84, -23.56, 16.49` | `[0.573, 0.819, -0.0]` | `90.0°` | `165.6` mm² | `STL` |
| `-21.77, -30.79, 16.49` | `[-0.573, -0.819, -0.0]` | `90.0°` | `159.8` mm² | `STL` |

## 6. Reference Photos

- [`references/photos/my_printer/WhatsApp Image 2026-12-29 at 9.29.17 PM (2).jpeg`](../../references/photos/my_printer/WhatsApp%20Image%202026-12-29%20at%209.29.17%20PM%20%282%29.jpeg)
- [`references/photos/my_printer/WhatsApp Image 2026-12-29 at 9.29.15 PM (1).jpeg`](../../references/photos/my_printer/WhatsApp%20Image%202026-12-29%20at%209.29.15%20PM%20%281%29.jpeg)
- [`references/photos/tech2c_original/XY_idler_left.jpg`](../../references/photos/tech2c_original/XY_idler_left.jpg)
- [`references/photos/tech2c_original/XY_idler_right.jpg`](../../references/photos/tech2c_original/XY_idler_right.jpg)

## 7. Suggested SolidCraft Modelling Order & Editable Parameters

### Modelling Order
1. Rear 2020 mounting flange (`15.75 × 34.0 mm`) with `2× M5` holes.
2. 3 horizontal bearing-fork ears creating two `9.00 mm` belt slots (`Z = [5.0, 14.0]` & `[19.0, 28.0]` → `14.00 mm` center gap).
3. Cut `M3` vertical axle bore (`Ø3.30 mm`) through all 3 ears + bottom/top `Ø4.8 mm` bearing bosses/spacers.

### Recommended Editable Parameters (for Parametric Rebuild / Web Configurator)
- `belt_slot_h` (`9.00 mm`) — fits `2× F623ZZ` (`8 mm` + `1 mm` flange/clearance)
- `belt_plane_gap` (`14.00 mm`) — **note `1.00 mm` delta vs `XY_Joiner` (`13.00 mm`)**
- `axle_d` (`3.30 mm` M3)

## 8. Critical Fits, Print Orientation & Open Questions

- **Critical fits:** Bearing stack height fits `2× F623ZZ` (`2 × 4 mm = 8 mm`) inside `9.0 mm` slot. Do NOT substitute unflanged `623ZZ` without washers!
- **Print orientation:** Rear flange or side face flat on build plate (STL `Z = 0` orientation prints cleanly without supports).
- **Open questions:**
- Verify whether future parametric `XY_Idler` + `XY_Joiner` should standardize on `14.00 mm` belt-plane spacing.

## 9. Acceptance Checks (Target Rebuild vs. Source STL)

| Check | Target Value | Allowed Tolerance |
|---|---|---|
| Bounding box (`ΔX × ΔY × ΔZ`) | `15.75 × 28.00 × 34.00 mm` | `±0.05 mm` per axis |
| Volume | `4,089.2 mm³` | `±1.0%` (`4,048.3..4,130.1 mm³`) |
| Primary holes / bores | `X` (-16.50, 9.25) Ø5.30, `X` (-16.50, 23.75) Ø5.30, `Z` (-15.25, -30.00) Ø3.30 | Center `±0.05 mm`, Ø `±0.05 mm` |
| Max surface deviation vs. STL | `original/tech2c/stl/XY_Idler.stl` | **`≤ 0.10 mm`** (95th pct `≤ 0.05 mm`; excl. intentional bug-fixes like non-manifold repair) |
| Watertightness | Single closed solid | `closed = true`, `0` non-manifold edges |

*Self-test note:* Primary envelope, plane heights, bore diameters, centers, and cross-section profile are fully specified across Sections 3–5 and both embedded images. Minor decorative corner radii `< 1.5 mm` not flagged in §5.2 should be matched visually against the Top/Front/Side drawings (`images/XY_Idler_drawing.png`) and verified by the `≤ 0.10 mm` surface-deviation check.
