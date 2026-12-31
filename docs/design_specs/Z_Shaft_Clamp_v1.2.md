# Z-006 — `Z_Shaft_Clamp_v1.2` Design Spec

> **Status / Qty:** `4 (active)` | **Source STL:** `original/tech2c/stl/Z_Shaft_Clamp_v1.2.stl` | **Existing `.sc` counterpart:** `cad/as_built/printed_parts/Z_Shaft_Clamp_v1.2.sc` | **Tag baseline:** `STL` (measured by `Vernier` via `trimesh`)

---

## 1. Purpose, Location & Mating Hardware

- **Purpose:** Holds the two `12 mm` hardened steel Z smooth rods `23.75 mm` in front of the rear inner frame face.
- **Location in printer:** Top and bottom of rear 2020 X-rails, flanking the leadscrew (`z_rod_x_off = 99.50 mm` from center).
- **Mating parts & hardware:**
- `Rail_2020_X` top & bottom rear (`2× M5×10` + T-nuts)
- `Z rod` (`Ø12 mm`, `12.30 mm` bore)
- **Inferred / unconfirmed details:** Top clamps confirmed olive green (`9.29.16 PM (1).jpeg`, `9.29.17 PM (2).jpeg`).

## 2. Source Metadata & Coordinate Frame

| Field | Value | Source |
|---|---|---|
| Source file | `original/tech2c/stl/Z_Shaft_Clamp_v1.2.stl` | `STL` |
| SHA-256 | `8be98ba2180979eff0340fe2d11a83be77b08ee0e509031575bc6b80b443ebaa` | `STL` |
| Licence | unknown — verify upstream Tech2C (Thingiverse 1752766) | `DIM` |
| Units | `mm` (verified vs. standard fasteners / rods / 2020) | `STD`/`STL` |
| Origin | `[0, 0, 0]` = native STL coordinate origin (bbox min `[-9.25, -42.50, 0.00]` mm) | `STL` |
| Axes | Right-handed (`+X`, `+Y`, `+Z` as stored in STL; print bed rests at `Z = 0.00 mm`) | `STL` |
| Converted-mesh `.sc` | `cad/as_built/printed_parts/Z_Shaft_Clamp_v1.2.sc` (`0` user parameters if converted mesh) | `CAD` |

## 3. Global Mesh Properties

| Property | Measured Value | Source |
|---|---|---|
| Bounding box min (`X, Y, Z`) | `[-9.25, -42.50, 0.00] mm` | `STL` |
| Bounding box max (`X, Y, Z`) | `[9.25, 10.50, 25.00] mm` | `STL` |
| Extents (`ΔX × ΔY × ΔZ`) | **`18.50 × 53.00 × 25.00 mm`** | `STL` |
| Volume | **`5,812.0 mm³`** (`5.81 cm³`) | `STL` |
| Surface area | `3,820.2 mm²` | `STL` |
| Center of mass | `[-0.03, -18.16, 6.02] mm` | `STL` |
| Triangles / vertices | `3,638` tris / `1,813` verts | `STL` |
| Shells / Euler | `1` shell(s) / Euler `-6` | `STL` |
| Watertight / non-manifold edges | **`True`** / `0` non-manifold edges | `STL` |

## 4. Dimensioned Drawings & Isometric Views

![Dimensioned Top, Front, Side and Section A-A drawing of Z_Shaft_Clamp_v1.2](images/Z_Shaft_Clamp_v1.2_drawing.png)

![Solid shaded dual-angle isometric views of Z_Shaft_Clamp_v1.2](images/Z_Shaft_Clamp_v1.2_iso.png)

## 5. Measured Features (Every Detected Loop, Cradle, Wall & Chamfer)

### 5.1 Holes, Hex Nut Traps & Slots / Pockets (Dense Orthogonal Slicing)

| ID | Type | Axis | Center (mm) | Measured Size | Depth & Span (mm) | Thru/Blind | Likely Design Intent (Tag) | Source |
|---|---|---|---|---|---|---|---|---|
| `F1` | Circular hole/bore | `X` | Y=`-10.50`, Z=`3.50` | Ø`3.30` mm | `10.28` (`-7.77..2.51`) | Blind / internal | M3 clearance (3.2–3.4 mm) (`STD`) | `STL` |
| `F2` | Slot / pocket / inner loop | `Y` | X=`0.00`, Z=`15.00` | `10.00 × 6.50` mm | `5.00` (`-22.51..-17.50`) | Blind / internal | M3 SHCS head / M3 nut pocket / 6 mm boss (`EST`) | `STL` |
| `F3` | Circular hole/bore | `Z` | X=`-0.00`, Y=`-32.50` | Ø`5.30` mm | `4.51` (`0.48..4.98`) | Blind / internal | M5 clearance (5.3–5.5 mm) (`STD`) | `STL` |

### 5.2 Partial Cylindrical Cradles, Rod Seats & Large Fillets

| ID | Surface | Axis | Center (mm) | Measured Ø (R) | Axial Span (mm) | Coverage | Fit RMSE | Source |
|---|---|---|---|---|---|---|---|---|
| `C1` | Concave cradle/bore | `Z` | X=`-0.00`, Y=`1.25` | Ø`12.30` (`R=6.15`) | `6.50` (`0.50..7.00`) | `81.9°` | `0.000` | `STL` |
| `C2` | Concave cradle/bore | `Z` | X=`-0.00`, Y=`1.25` | Ø`12.30` (`R=6.15`) | `6.50` (`0.50..7.00`) | `81.9°` | `0.000` | `STL` |
| `C3` | Concave cradle/bore | `Z` | X=`-0.00`, Y=`1.25` | Ø`12.30` (`R=6.15`) | `6.50` (`0.50..7.00`) | `80.3°` | `0.000` | `STL` |

### 5.3 Major Axis-Aligned Planar Faces (Walls, Flanges & Steps)

| Facing | Plane Coordinate | Area | Bounding Span (mm) | Source |
|---|---|---|---|---|
| `+X` | `X = 9.25` mm | `280.2` mm² | `X[9.2..9.2] Y[-37.8..1.7] Z[0.5..20.2]` | `STL` |
| `+X` | `X = 2.50` mm | `60.6` mm² | `X[2.5..2.5] Y[-15.0..-4.4] Z[0.5..7.0]` | `STL` |
| `+X` | `X = -5.00` mm | `32.5` mm² | `X[-5.0..-5.0] Y[-22.5..-17.5] Z[11.8..18.2]` | `STL` |
| `-X` | `X = -9.25` mm | `249.8` mm² | `X[-9.2..-9.2] Y[-37.8..1.7] Z[0.5..20.2]` | `STL` |
| `-X` | `X = 4.25` mm | `61.7` mm² | `X[4.2..4.2] Y[-14.0..-3.2] Z[0.5..7.0]` | `STL` |
| `-X` | `X = -7.75` mm | `37.0` mm² | `X[-7.8..-7.8] Y[-14.0..-7.0] Z[0.5..7.0]` | `STL` |
| `+Y` | `Y = -17.50` mm | `211.0` mm² | `X[-9.2..9.2] Y[-17.5..-17.5] Z[9.5..25.0]` | `STL` |
| `+Y` | `Y = -15.00` mm | `43.9` mm² | `X[2.5..9.2] Y[-15.0..-15.0] Z[0.5..7.0]` | `STL` |
| `+Y` | `Y = -14.00` mm | `9.8` mm² | `X[-9.2..-7.8] Y[-14.0..-14.0] Z[0.5..7.0]` | `STL` |
| `-Y` | `Y = -22.50` mm | `294.3` mm² | `X[-9.2..9.2] Y[-22.5..-22.5] Z[5.0..25.0]` | `STL` |
| `-Y` | `Y = -42.50` mm | `40.5` mm² | `X[-4.5..4.5] Y[-42.5..-42.5] Z[0.5..5.0]` | `STL` |
| `-Y` | `Y = -14.00` mm | `32.5` mm² | `X[4.2..9.2] Y[-14.0..-14.0] Z[0.5..7.0]` | `STL` |
| `+Z` | `Z = 5.00` mm | `337.2` mm² | `X[-9.2..9.2] Y[-42.5..-22.5] Z[5.0..5.0]` | `STL` |
| `+Z` | `Z = 7.00` mm | `281.2` mm² | `X[-9.2..9.2] Y[-15.0..10.5] Z[7.0..7.0]` | `STL` |
| `+Z` | `Z = 11.75` mm | `50.0` mm² | `X[-5.0..5.0] Y[-22.5..-17.5] Z[11.8..11.8]` | `STL` |
| `-Z` | `Z = -0.00` mm | `647.8` mm² | `X[-8.8..8.8] Y[-42.0..10.0] Z[0.0..0.0]` | `STL` |
| `-Z` | `Z = 18.25` mm | `50.0` mm² | `X[-5.0..5.0] Y[-22.5..-17.5] Z[18.2..18.2]` | `STL` |

### 5.4 Major Angled Planar Faces (Chamfers, Gussets & Ramps)

| Center (X, Y, Z mm) | Unit Normal | Angle from Z | Area | Source |
|---|---|---|---|---|
| `0.00, -16.25, 8.25` | `[0.0, 0.707, 0.707]` | `45.0°` | `65.4` mm² | `STL` |
| `9.00, -18.04, 0.25` | `[0.707, 0.0, -0.707]` | `45.0°` | `26.7` mm² | `STL` |
| `-9.00, -19.66, 0.25` | `[-0.707, 0.0, -0.707]` | `45.0°` | `22.4` mm² | `STL` |

## 6. Reference Photos

- [`references/photos/my_printer/WhatsApp Image 2026-12-29 at 9.29.16 PM (1).jpeg`](../../references/photos/my_printer/WhatsApp%20Image%202026-12-29%20at%209.29.16%20PM%20%281%29.jpeg)
- [`references/photos/my_printer/WhatsApp Image 2026-12-29 at 9.29.17 PM (2).jpeg`](../../references/photos/my_printer/WhatsApp%20Image%202026-12-29%20at%209.29.17%20PM%20%282%29.jpeg)
- [`references/photos/tech2c_original/rear_view.jpg`](../../references/photos/tech2c_original/rear_view.jpg)

## 7. Suggested SolidCraft Modelling Order & Editable Parameters

### Modelling Order
1. Mounting base (`18.5 × 53.0 mm` footprint, `25.0 mm` tall) with `2× M5` holes.
2. `Ø12.30 mm` vertical rod bore centered `23.75 mm` from inner rail face + pinch slit/collar.

### Recommended Editable Parameters (for Parametric Rebuild / Web Configurator)
- `z_rod_d` (`12.30 mm` w/ clearance)
- `rod_offset_y` (`23.75 mm` — **critical datum!**)

## 8. Critical Fits, Print Orientation & Open Questions

- **Critical fits:** `23.75 mm` setback works cleanly with side-mounted `Z_Carriage` (`bed_side_rear_y = z_rod_y + 21 mm`).
- **Print orientation:** Flat bottom face (`Z = 0`) on bed; no supports.
- **Open questions:**
- Verify exact Z rod cut length (`400 mm EST`, protrudes ~50–70 mm above top rail).

## 9. Acceptance Checks (Target Rebuild vs. Source STL)

| Check | Target Value | Allowed Tolerance |
|---|---|---|
| Bounding box (`ΔX × ΔY × ΔZ`) | `18.50 × 53.00 × 25.00 mm` | `±0.05 mm` per axis |
| Volume | `5,812.0 mm³` | `±1.0%` (`5,753.9..5,870.1 mm³`) |
| Primary holes / bores | `X` (-10.50, 3.50) Ø3.30, `Z` (-0.00, -32.50) Ø5.30 | Center `±0.05 mm`, Ø `±0.05 mm` |
| Max surface deviation vs. STL | `original/tech2c/stl/Z_Shaft_Clamp_v1.2.stl` | **`≤ 0.10 mm`** (95th pct `≤ 0.05 mm`; excl. intentional bug-fixes like non-manifold repair) |
| Watertightness | Single closed solid | `closed = true`, `0` non-manifold edges |

*Self-test note:* Primary envelope, plane heights, bore diameters, centers, and cross-section profile are fully specified across Sections 3–5 and both embedded images. Minor decorative corner radii `< 1.5 mm` not flagged in §5.2 should be matched visually against the Top/Front/Side drawings (`images/Z_Shaft_Clamp_v1.2_drawing.png`) and verified by the `≤ 0.10 mm` surface-deviation check.
