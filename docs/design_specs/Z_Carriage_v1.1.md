# Z-001 — `Z_Carriage_v1.1` Design Spec

> **Status / Qty:** `2 (legacy `As_Built` config — superseded by parametric `Z-003`)` | **Source STL:** `original/tech2c/stl/Z_Carriage_v1.1.stl` | **Existing `.sc` counterpart:** `cad/as_built/printed_parts/Z_Carriage_v1.1.sc` | **Tag baseline:** `STL` (measured by `Vernier` via `trimesh`)

---

## 1. Purpose, Location & Mating Hardware

- **Purpose:** Clamps one `LM12LUU` (`12×21×57 mm`) linear bearing per side using `2× Z_Carriage_clamp_v1.1`. Superseded in `Redesigned_Z_Bushing` config by parametric `HyperCube_Z_Carriage_Printed_Bushing.sc` (`Z-003`).
- **Location in printer:** Bolted to the **outside faces** of the bed carriage's 285 mm side rails (`z_rod_x_off = 99.50 mm`).
- **Mating parts & hardware:**
- `BED-RAIL-SIDE` (`2× M5×10` + T-nuts, `32.00 mm` pitch)
- `2× Z_Carriage_clamp_v1.1` (`4× M3`, `26.00 × ~29.25 mm` — **zip-tied** on physical printer!)
- `LM12LUU` (`12×21×57 mm` in `Ø21.30 mm` cradle)
- **Inferred / unconfirmed details:** Confirmed olive green, held onto steel `LM12LUU` with white zip-ties (`9.29.16 PM (2).jpeg`, `9.29.17 PM (1).jpeg`).

## 2. Source Metadata & Coordinate Frame

| Field | Value | Source |
|---|---|---|
| Source file | `original/tech2c/stl/Z_Carriage_v1.1.stl` | `STL` |
| SHA-256 | `902af78c913d8656bcbbeecf87060eedf340f7823af8d761339dcadabb3bab03` | `STL` |
| Licence | unknown — verify upstream Tech2C (Thingiverse 1752766) | `DIM` |
| Units | `mm` (verified vs. standard fasteners / rods / 2020) | `STD`/`STL` |
| Origin | `[0, 0, 0]` = native STL coordinate origin (bbox min `[-13.50, -89.50, 0.00]` mm) | `STL` |
| Axes | Right-handed (`+X`, `+Y`, `+Z` as stored in STL; print bed rests at `Z = 0.00 mm`) | `STL` |
| Converted-mesh `.sc` | `cad/as_built/printed_parts/Z_Carriage_v1.1.sc` (`0` user parameters if converted mesh) | `CAD` |

## 3. Global Mesh Properties

| Property | Measured Value | Source |
|---|---|---|
| Bounding box min (`X, Y, Z`) | `[-13.50, -89.50, 0.00] mm` | `STL` |
| Bounding box max (`X, Y, Z`) | `[28.50, -26.50, 12.00] mm` | `STL` |
| Extents (`ΔX × ΔY × ΔZ`) | **`42.00 × 63.00 × 12.00 mm`** | `STL` |
| Volume | **`12,660.7 mm³`** (`12.66 cm³`) | `STL` |
| Surface area | `7,707.5 mm²` | `STL` |
| Center of mass | `[7.50, -58.00, 4.42] mm` | `STL` |
| Triangles / vertices | `5,758` tris / `2,869` verts | `STL` |
| Shells / Euler | `1` shell(s) / Euler `-10` | `STL` |
| Watertight / non-manifold edges | **`True`** / `0` non-manifold edges | `STL` |

## 4. Dimensioned Drawings & Isometric Views

![Dimensioned Top, Front, Side and Section A-A drawing of Z_Carriage_v1.1](images/Z_Carriage_v1.1_drawing.png)

![Solid shaded dual-angle isometric views of Z_Carriage_v1.1](images/Z_Carriage_v1.1_iso.png)

## 5. Measured Features (Every Detected Loop, Cradle, Wall & Chamfer)

### 5.1 Holes, Hex Nut Traps & Slots / Pockets (Dense Orthogonal Slicing)

| ID | Type | Axis | Center (mm) | Measured Size | Depth & Span (mm) | Thru/Blind | Likely Design Intent (Tag) | Source |
|---|---|---|---|---|---|---|---|---|
| `F1` | Circular hole/bore | `Z` | X=`-8.50`, Y=`-58.00` | Ø`5.30` mm | `4.61` (`0.38..5.00`) | Blind / internal | M5 clearance (5.3–5.5 mm) (`STD`) | `STL` |
| `F2` | Circular hole/bore | `Z` | X=`-5.50`, Y=`-72.75` | Ø`3.30` mm | `11.62` (`0.38..12.00`) | Blind / internal | M3 clearance (3.2–3.4 mm) (`STD`) | `STL` |
| `F3` | Circular hole/bore | `Z` | X=`-5.50`, Y=`-43.50` | Ø`3.30` mm | `11.62` (`0.38..12.00`) | Blind / internal | M3 clearance (3.2–3.4 mm) (`STD`) | `STL` |
| `F4` | Slot / pocket / inner loop | `Z` | X=`7.50`, Y=`-58.00` | `15.30 × 57.40` mm | `0.40` (`4.39..4.80`) | Blind / internal | LM8UU / LM8LUU (Ø15 mm OD) seat (`STD`) | `STL` |
| `F5` | Circular hole/bore | `Z` | X=`20.50`, Y=`-72.75` | Ø`3.30` mm | `11.62` (`0.38..12.00`) | Blind / internal | M3 clearance (3.2–3.4 mm) (`STD`) | `STL` |
| `F6` | Circular hole/bore | `Z` | X=`20.50`, Y=`-43.50` | Ø`3.30` mm | `11.62` (`0.38..12.00`) | Blind / internal | M3 clearance (3.2–3.4 mm) (`STD`) | `STL` |
| `F7` | Circular hole/bore | `Z` | X=`23.50`, Y=`-58.00` | Ø`5.30` mm | `4.61` (`0.38..5.00`) | Blind / internal | M5 clearance (5.3–5.5 mm) (`STD`) | `STL` |

### 5.2 Partial Cylindrical Cradles, Rod Seats & Large Fillets

| ID | Surface | Axis | Center (mm) | Measured Ø (R) | Axial Span (mm) | Coverage | Fit RMSE | Source |
|---|---|---|---|---|---|---|---|---|
| `C1` | Concave cradle/bore | `Y` | X=`7.50`, Z=`12.00` | Ø`21.30` (`R=10.65`) | `57.40` (`-86.70..-29.30`) | `79.2°` | `0.000` | `STL` |
| `C2` | Concave cradle/bore | `Y` | X=`7.50`, Z=`12.00` | Ø`21.30` (`R=10.65`) | `57.40` (`-86.70..-29.30`) | `79.2°` | `0.000` | `STL` |
| `C3` | Concave cradle/bore | `Z` | X=`20.50`, Y=`-43.50` | Ø`3.30` (`R=1.65`) | `11.50` (`0.50..12.00`) | `78.8°` | `0.000` | `STL` |
| `C4` | Concave cradle/bore | `Z` | X=`-5.50`, Y=`-72.75` | Ø`3.30` (`R=1.65`) | `11.50` (`0.50..12.00`) | `78.8°` | `0.000` | `STL` |
| `C5` | Concave cradle/bore | `Z` | X=`20.50`, Y=`-72.75` | Ø`3.30` (`R=1.65`) | `11.50` (`0.50..12.00`) | `78.8°` | `0.000` | `STL` |
| `C6` | Concave cradle/bore | `Z` | X=`20.50`, Y=`-43.50` | Ø`3.30` (`R=1.65`) | `11.50` (`0.50..12.00`) | `78.8°` | `0.000` | `STL` |
| `C7` | Concave cradle/bore | `Z` | X=`-5.50`, Y=`-72.75` | Ø`3.30` (`R=1.65`) | `11.50` (`0.50..12.00`) | `78.8°` | `0.000` | `STL` |
| `C8` | Concave cradle/bore | `Z` | X=`20.50`, Y=`-43.50` | Ø`3.30` (`R=1.65`) | `11.50` (`0.50..12.00`) | `78.8°` | `0.000` | `STL` |
| `C9` | Concave cradle/bore | `Z` | X=`20.50`, Y=`-72.75` | Ø`3.30` (`R=1.65`) | `11.50` (`0.50..12.00`) | `78.8°` | `0.000` | `STL` |
| `C10` | Concave cradle/bore | `Z` | X=`-5.50`, Y=`-43.50` | Ø`3.30` (`R=1.65`) | `11.50` (`0.50..12.00`) | `78.8°` | `0.000` | `STL` |
| `C11` | Concave cradle/bore | `Z` | X=`-5.50`, Y=`-43.50` | Ø`3.30` (`R=1.65`) | `11.50` (`0.50..12.00`) | `78.8°` | `0.000` | `STL` |
| `C12` | Concave cradle/bore | `Z` | X=`-5.50`, Y=`-43.50` | Ø`3.30` (`R=1.65`) | `11.50` (`0.50..12.00`) | `78.8°` | `0.000` | `STL` |
| `C13` | Concave cradle/bore | `Z` | X=`20.50`, Y=`-43.50` | Ø`3.30` (`R=1.65`) | `11.50` (`0.50..12.00`) | `78.8°` | `0.000` | `STL` |
| `C14` | Concave cradle/bore | `Z` | X=`-5.50`, Y=`-43.50` | Ø`3.30` (`R=1.65`) | `11.50` (`0.50..12.00`) | `78.8°` | `0.000` | `STL` |
| `C15` | Concave cradle/bore | `Z` | X=`-5.50`, Y=`-72.75` | Ø`3.30` (`R=1.65`) | `11.50` (`0.50..12.00`) | `78.8°` | `0.000` | `STL` |
| `C16` | Concave cradle/bore | `Z` | X=`20.50`, Y=`-72.75` | Ø`3.30` (`R=1.65`) | `11.50` (`0.50..12.00`) | `78.8°` | `0.000` | `STL` |
| `C17` | Concave cradle/bore | `Z` | X=`20.50`, Y=`-72.75` | Ø`3.30` (`R=1.65`) | `11.50` (`0.50..12.00`) | `78.8°` | `0.000` | `STL` |
| `C18` | Concave cradle/bore | `Z` | X=`-5.50`, Y=`-72.75` | Ø`3.30` (`R=1.65`) | `11.50` (`0.50..12.00`) | `78.8°` | `0.000` | `STL` |

### 5.3 Major Axis-Aligned Planar Faces (Walls, Flanges & Steps)

| Facing | Plane Coordinate | Area | Bounding Span (mm) | Source |
|---|---|---|---|---|
| `+X` | `X = 23.50` mm | `448.5` mm² | `X[23.5..23.5] Y[-89.5..-26.5] Z[0.5..12.0]` | `STL` |
| `+X` | `X = -3.15` mm | `10.8` mm² | `X[-3.1..-3.1] Y[-86.7..-29.3] Z[11.5..12.0]` | `STL` |
| `-X` | `X = -8.50` mm | `448.5` mm² | `X[-8.5..-8.5] Y[-89.5..-26.5] Z[0.5..12.0]` | `STL` |
| `-X` | `X = 18.15` mm | `10.8` mm² | `X[18.1..18.1] Y[-86.7..-29.3] Z[11.5..12.0]` | `STL` |
| `+Y` | `Y = -26.50` mm | `301.7` mm² | `X[-8.5..23.5] Y[-26.5..-26.5] Z[0.5..12.0]` | `STL` |
| `+Y` | `Y = -86.70` mm | `111.8` mm² | `X[-3.1..18.1] Y[-86.7..-86.7] Z[1.4..12.0]` | `STL` |
| `-Y` | `Y = -89.50` mm | `301.7` mm² | `X[-8.5..23.5] Y[-89.5..-89.5] Z[0.5..12.0]` | `STL` |
| `-Y` | `Y = -29.30` mm | `111.8` mm² | `X[-3.1..18.1] Y[-29.3..-29.3] Z[1.4..12.0]` | `STL` |
| `+Z` | `Z = 12.00` mm | `529.4` mm² | `X[-10.3..25.3] Y[-89.5..-26.5] Z[12.0..12.0]` | `STL` |
| `+Z` | `Z = 5.00` mm | `200.0` mm² | `X[-13.5..28.5] Y[-63.0..-53.0] Z[5.0..5.0]` | `STL` |
| `+Z` | `Z = 1.36` mm | `60.0` mm² | `X[7.0..8.0] Y[-86.7..-29.3] Z[1.4..1.4]` | `STL` |
| `-Z` | `Z = -0.00` mm | `1927.6` mm² | `X[-13.0..28.0] Y[-89.0..-27.0] Z[0.0..0.0]` | `STL` |

### 5.4 Major Angled Planar Faces (Chamfers, Gussets & Ramps)

| Center (X, Y, Z mm) | Unit Normal | Angle from Z | Area | Source |
|---|---|---|---|---|
| `7.50, -51.61, 8.24` | `[-0.0, -0.919, 0.394]` | `66.8°` | `131.4` mm² | `STL` |
| `7.50, -64.39, 8.24` | `[0.0, 0.919, 0.394]` | `66.8°` | `131.4` mm² | `STL` |
| `25.14, -49.68, 5.40` | `[0.914, 0.406, -0.0]` | `90.0°` | `86.5` mm² | `STL` |
| `-10.14, -49.68, 5.40` | `[-0.914, 0.406, 0.0]` | `90.0°` | `86.5` mm² | `STL` |
| `25.14, -66.32, 5.40` | `[0.914, -0.406, -0.0]` | `90.0°` | `86.5` mm² | `STL` |
| `-10.14, -66.32, 5.40` | `[-0.914, -0.406, 0.0]` | `90.0°` | `86.5` mm² | `STL` |
| `1.16, -58.00, 3.45` | `[0.596, 0.0, 0.803]` | `36.6°` | `60.0` mm² | `STL` |
| `3.43, -58.00, 2.17` | `[0.383, 0.0, 0.924]` | `22.5°` | `60.0` mm² | `STL` |

## 6. Reference Photos

- [`references/photos/my_printer/WhatsApp Image 2026-12-29 at 9.29.16 PM (2).jpeg`](../../references/photos/my_printer/WhatsApp%20Image%202026-12-29%20at%209.29.16%20PM%20%282%29.jpeg)
- [`references/photos/my_printer/WhatsApp Image 2026-12-29 at 9.29.17 PM (1).jpeg`](../../references/photos/my_printer/WhatsApp%20Image%202026-12-29%20at%209.29.17%20PM%20%281%29.jpeg)
- [`references/photos/tech2c_original/Z_and_Bed.jpg`](../../references/photos/tech2c_original/Z_and_Bed.jpg)
- [`references/photos/tech2c_original/Z_motor.jpg`](../../references/photos/tech2c_original/Z_motor.jpg)

## 7. Suggested SolidCraft Modelling Order & Editable Parameters

### Modelling Order
1. T-flange profile (`42.0 × 63.0 × 5.0 mm` ears, central barrel `Z = 0..12.0 mm`).
2. Cut `Ø21.30 mm` semicylindrical `LM12LUU` cradle (`57.40 mm` span) with `2× 3.0 mm` axial end lips (`Ø13.00 mm` pass-through rod bore).
3. Cut `2× M5` (`Ø5.30 mm`, `32.00 mm` pitch) + `4× M3` clamp holes (`Ø3.30 mm`, note slight `0.25 mm` Y asymmetry in original STL).

### Recommended Editable Parameters (for Parametric Rebuild / Web Configurator)
- `rod_offset` (`12.00 mm` — **CRITICAL drop-in interface**)
- `mount_pitch` (`32.00 mm`)
- `flange_t` (`5.00 mm`)
- `carriage_L` (`63.00 mm` vs `45.00 mm` in `Z-003`)
- `bearing_od` (`21.30 mm`)

## 8. Critical Fits, Print Orientation & Open Questions

- **Critical fits:** `rod_offset = 12.00 mm`, `mount_pitch = 32.00 mm`, `flange_t = 5.00 mm` define the drop-in Z-carriage interface contract.
- **Print orientation:** Flat rear mounting face (`Z = 0`) on build plate; no supports.
- **Open questions:**
- Minor `0.25 mm` clamp-hole Y asymmetry (`-72.75` vs `-43.50` around `-58.00`) — symmetrize in any parametric rebuild.

## 9. Acceptance Checks (Target Rebuild vs. Source STL)

| Check | Target Value | Allowed Tolerance |
|---|---|---|
| Bounding box (`ΔX × ΔY × ΔZ`) | `42.00 × 63.00 × 12.00 mm` | `±0.05 mm` per axis |
| Volume | `12,660.7 mm³` | `±1.0%` (`12,534.1..12,787.3 mm³`) |
| Primary holes / bores | `Z` (-8.50, -58.00) Ø5.30, `Z` (-5.50, -72.75) Ø3.30, `Z` (-5.50, -43.50) Ø3.30, `Z` (20.50, -72.75) Ø3.30, `Z` (20.50, -43.50) Ø3.30, `Z` (23.50, -58.00) Ø5.30 | Center `±0.05 mm`, Ø `±0.05 mm` |
| Max surface deviation vs. STL | `original/tech2c/stl/Z_Carriage_v1.1.stl` | **`≤ 0.10 mm`** (95th pct `≤ 0.05 mm`; excl. intentional bug-fixes like non-manifold repair) |
| Watertightness | Single closed solid | `closed = true`, `0` non-manifold edges |

*Self-test note:* Primary envelope, plane heights, bore diameters, centers, and cross-section profile are fully specified across Sections 3–5 and both embedded images. Minor decorative corner radii `< 1.5 mm` not flagged in §5.2 should be matched visually against the Top/Front/Side drawings (`images/Z_Carriage_v1.1_drawing.png`) and verified by the `≤ 0.10 mm` surface-deviation check.
