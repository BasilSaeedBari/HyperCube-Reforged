# Z-004 — `Z_Motor_v1.1` Design Spec

> **Status / Qty:** `1 (active)` | **Source STL:** `original/tech2c/stl/Z_Motor_v1.1.stl` | **Existing `.sc` counterpart:** `cad/as_built/printed_parts/Z_Motor_v1.1.sc` | **Tag baseline:** `STL` (measured by `Vernier` via `trimesh`)

---

## 1. Purpose, Location & Mating Hardware

- **Purpose:** Mounts the Z-axis NEMA 17 stepper motor vertically so the `T8×8` leadscrew center lies `22.50 mm` in front of the rear inner frame face.
- **Location in printer:** Bottom-rear 2020 X-rail inner face, centered at `X = frame_w / 2`.
- **Mating parts & hardware:**
- `Rail_2020_X` bottom-rear (`2× M5×10` + T-nuts, `65.00 mm` pitch)
- `NEMA 17` (`4× M3`, `31×31 mm` pitch, `Ø22.2 mm` pilot)
- `5×8 mm` flexible coupler above
- **Inferred / unconfirmed details:** Mounting orientation inferred from Tech2C `Z_motor.jpg` (not fully visible in user's `my_printer` photos).

## 2. Source Metadata & Coordinate Frame

| Field | Value | Source |
|---|---|---|
| Source file | `original/tech2c/stl/Z_Motor_v1.1.stl` | `STL` |
| SHA-256 | `ad27bbcf88b4712cdaf80c6167592ee670e700a76bfbbd8334200f9d6d351dec` | `STL` |
| Licence | unknown — verify upstream Tech2C (Thingiverse 1752766) | `DIM` |
| Units | `mm` (verified vs. standard fasteners / rods / 2020) | `STD`/`STL` |
| Origin | `[0, 0, 0]` = native STL coordinate origin (bbox min `[-39.50, -42.50, 0.00]` mm) | `STL` |
| Axes | Right-handed (`+X`, `+Y`, `+Z` as stored in STL; print bed rests at `Z = 0.00 mm`) | `STL` |
| Converted-mesh `.sc` | `cad/as_built/printed_parts/Z_Motor_v1.1.sc` (`0` user parameters if converted mesh) | `CAD` |

## 3. Global Mesh Properties

| Property | Measured Value | Source |
|---|---|---|
| Bounding box min (`X, Y, Z`) | `[-39.50, -42.50, 0.00] mm` | `STL` |
| Bounding box max (`X, Y, Z`) | `[39.50, 21.50, 25.00] mm` | `STL` |
| Extents (`ΔX × ΔY × ΔZ`) | **`79.00 × 64.00 × 25.00 mm`** | `STL` |
| Volume | **`19,256.1 mm³`** (`19.26 cm³`) | `STL` |
| Surface area | `9,876.7 mm²` | `STL` |
| Center of mass | `[-0.00, -11.70, 5.33] mm` | `STL` |
| Triangles / vertices | `6,604` tris / `3,288` verts | `STL` |
| Shells / Euler | `1` shell(s) / Euler `-14` | `STL` |
| Watertight / non-manifold edges | **`True`** / `0` non-manifold edges | `STL` |

## 4. Dimensioned Drawings & Isometric Views

![Dimensioned Top, Front, Side and Section A-A drawing of Z_Motor_v1.1](images/Z_Motor_v1.1_drawing.png)

![Solid shaded dual-angle isometric views of Z_Motor_v1.1](images/Z_Motor_v1.1_iso.png)

## 5. Measured Features (Every Detected Loop, Cradle, Wall & Chamfer)

### 5.1 Holes, Hex Nut Traps & Slots / Pockets (Dense Orthogonal Slicing)

| ID | Type | Axis | Center (mm) | Measured Size | Depth & Span (mm) | Thru/Blind | Likely Design Intent (Tag) | Source |
|---|---|---|---|---|---|---|---|---|
| `F1` | Circular hole/bore | `Y` | X=`-32.50`, Z=`15.00` | Ø`5.30` mm | `5.00` (`-22.51..-17.51`) | Blind / internal | M5 clearance (5.3–5.5 mm) (`STD`) | `STL` |
| `F2` | Circular hole/bore | `Y` | X=`32.50`, Z=`15.00` | Ø`5.30` mm | `5.00` (`-22.51..-17.51`) | Blind / internal | M5 clearance (5.3–5.5 mm) (`STD`) | `STL` |
| `F3` | Circular hole/bore | `Z` | X=`-15.50`, Y=`-15.50` | Ø`3.30` mm | `5.51` (`0.48..5.99`) | Blind / internal | M3 clearance (3.2–3.4 mm) (`STD`) | `STL` |
| `F4` | Circular hole/bore | `Z` | X=`-15.50`, Y=`15.50` | Ø`3.30` mm | `5.51` (`0.48..5.99`) | Blind / internal | M3 clearance (3.2–3.4 mm) (`STD`) | `STL` |
| `F5` | Slot / pocket / inner loop | `Z` | X=`0.00`, Y=`-32.50` | `27.52 × 6.52` mm | `4.76` (`0.23..4.98`) | Blind / internal | M3 SHCS head / M3 nut pocket / 6 mm boss (`EST`) | `STL` |
| `F6` | Circular hole/bore | `Z` | X=`-0.00`, Y=`-0.00` | Ø`22.20` mm | `5.51` (`0.48..5.99`) | Blind / internal | NEMA 17 pilot (Ø22 mm) / T8 nut flange (Ø22 mm) (`STD`) | `STL` |
| `F7` | Circular hole/bore | `Z` | X=`15.50`, Y=`-15.50` | Ø`3.30` mm | `5.51` (`0.48..5.99`) | Blind / internal | M3 clearance (3.2–3.4 mm) (`STD`) | `STL` |
| `F8` | Circular hole/bore | `Z` | X=`15.50`, Y=`15.50` | Ø`3.30` mm | `5.51` (`0.48..5.99`) | Blind / internal | M3 clearance (3.2–3.4 mm) (`STD`) | `STL` |

### 5.2 Partial Cylindrical Cradles, Rod Seats & Large Fillets

| ID | Surface | Axis | Center (mm) | Measured Ø (R) | Axial Span (mm) | Coverage | Fit RMSE | Source |
|---|---|---|---|---|---|---|---|---|
| `C1` | Concave cradle/bore | `Z` | X=`0.00`, Y=`-0.00` | Ø`22.20` (`R=11.10`) | `5.50` (`0.50..6.00`) | `78.7°` | `0.000` | `STL` |
| `C2` | Concave cradle/bore | `Z` | X=`0.00`, Y=`0.00` | Ø`22.20` (`R=11.10`) | `5.50` (`0.50..6.00`) | `78.7°` | `0.000` | `STL` |
| `C3` | Concave cradle/bore | `Z` | X=`-0.00`, Y=`0.00` | Ø`22.20` (`R=11.10`) | `5.50` (`0.50..6.00`) | `78.7°` | `0.000` | `STL` |
| `C4` | Concave cradle/bore | `Z` | X=`-0.00`, Y=`-0.00` | Ø`22.20` (`R=11.10`) | `5.50` (`0.50..6.00`) | `78.7°` | `0.000` | `STL` |

### 5.3 Major Axis-Aligned Planar Faces (Walls, Flanges & Steps)

| Facing | Plane Coordinate | Area | Bounding Span (mm) | Source |
|---|---|---|---|---|
| `+X` | `X = 27.00` mm | `285.0` mm² | `X[27.0..27.0] Y[-17.5..1.5] Z[0.5..25.0]` | `STL` |
| `+X` | `X = -22.00` mm | `275.5` mm² | `X[-22.0..-22.0] Y[-22.5..1.5] Z[6.0..25.0]` | `STL` |
| `+X` | `X = 22.00` mm | `200.0` mm² | `X[22.0..22.0] Y[-42.5..21.5] Z[0.5..6.0]` | `STL` |
| `-X` | `X = -27.00` mm | `285.0` mm² | `X[-27.0..-27.0] Y[-17.5..1.5] Z[0.5..25.0]` | `STL` |
| `-X` | `X = 22.00` mm | `275.5` mm² | `X[22.0..22.0] Y[-22.5..1.5] Z[6.0..25.0]` | `STL` |
| `-X` | `X = -22.00` mm | `200.0` mm² | `X[-22.0..-22.0] Y[-42.5..21.5] Z[0.5..6.0]` | `STL` |
| `+Y` | `Y = -17.50` mm | `468.4` mm² | `X[-39.5..39.5] Y[-17.5..-17.5] Z[0.5..25.0]` | `STL` |
| `+Y` | `Y = 21.50` mm | `242.0` mm² | `X[-22.0..22.0] Y[21.5..21.5] Z[0.5..6.0]` | `STL` |
| `+Y` | `Y = -35.25` mm | `55.2` mm² | `X[-11.1..11.1] Y[-35.2..-35.2] Z[0.5..5.0]` | `STL` |
| `-Y` | `Y = -22.50` mm | `757.4` mm² | `X[-39.5..39.5] Y[-22.5..-22.5] Z[0.5..25.0]` | `STL` |
| `-Y` | `Y = -42.50` mm | `198.0` mm² | `X[-22.0..22.0] Y[-42.5..-42.5] Z[0.5..5.0]` | `STL` |
| `-Y` | `Y = -29.75` mm | `55.2` mm² | `X[-11.1..11.1] Y[-29.8..-29.8] Z[0.5..5.0]` | `STL` |
| `+Z` | `Z = 6.00` mm | `1514.8` mm² | `X[-22.0..22.0] Y[-22.5..21.5] Z[6.0..6.0]` | `STL` |
| `+Z` | `Z = 5.00` mm | `725.3` mm² | `X[-22.0..22.0] Y[-42.5..-22.5] Z[5.0..5.0]` | `STL` |
| `+Z` | `Z = 25.00` mm | `75.0` mm² | `X[-29.5..29.5] Y[-22.5..-17.5] Z[25.0..25.0]` | `STL` |
| `-Z` | `Z = -0.00` mm | `2371.1` mm² | `X[-39.0..39.0] Y[-42.0..21.0] Z[0.0..0.0]` | `STL` |

### 5.4 Major Angled Planar Faces (Chamfers, Gussets & Ramps)

| Center (X, Y, Z mm) | Unit Normal | Angle from Z | Area | Source |
|---|---|---|---|---|
| `0.00, -8.00, 15.50` | `[0.0, 0.707, 0.707]` | `45.0°` | `268.7` mm² | `STL` |
| `34.50, -20.00, 20.00` | `[0.707, 0.0, 0.707]` | `45.0°` | `70.7` mm² | `STL` |
| `-34.50, -20.00, 20.00` | `[-0.707, 0.0, 0.707]` | `45.0°` | `70.7` mm² | `STL` |
| `0.00, -42.25, 0.25` | `[0.0, -0.707, -0.707]` | `45.0°` | `30.8` mm² | `STL` |
| `0.00, 21.25, 0.25` | `[0.0, 0.707, -0.707]` | `45.0°` | `30.8` mm² | `STL` |
| `21.75, -10.50, 0.25` | `[0.707, 0.0, -0.707]` | `45.0°` | `28.3` mm² | `STL` |
| `-21.75, -10.50, 0.25` | `[-0.707, 0.0, -0.707]` | `45.0°` | `28.3` mm² | `STL` |
| `0.00, -22.25, 0.25` | `[0.0, -0.707, -0.707]` | `45.0°` | `24.7` mm² | `STL` |

## 6. Reference Photos

- [`references/photos/tech2c_original/Z_motor.jpg`](../../references/photos/tech2c_original/Z_motor.jpg)
- [`references/photos/tech2c_original/rear_view.jpg`](../../references/photos/tech2c_original/rear_view.jpg)

## 7. Suggested SolidCraft Modelling Order & Editable Parameters

### Modelling Order
1. Rear 2020 flange (`79.0 × 25.0 mm`) with `2× M5` holes (`65.0 mm` pitch).
2. Horizontal NEMA 17 shelf extending `64.0 mm` in `+Y` with `Ø22.2 mm` pilot bore at `22.50 mm` offset from inner rail face + `4× M3` holes (`31×31 mm`).
3. Flanking triangular gusset ribs + corner fillets.

### Recommended Editable Parameters (for Parametric Rebuild / Web Configurator)
- `ls_offset` (`22.50 mm`) — inner rail face to leadscrew axis (**CRITICAL datum** matching `Z_Shaft_Clamp_v1.2` `23.75 mm` & `Z_nut_mount_v1.1` `16.00 mm`)
- `mount_pitch` (`65.00 mm`)
- `motor_pitch` (`31.00 mm`)

## 8. Critical Fits, Print Orientation & Open Questions

- **Critical fits:** `22.50 mm` leadscrew offset aligns vertically with `Z_nut_mount_v1.1` (`bed_cross_rear_y = z_ls_y - 16.0 mm`).
- **Print orientation:** Motor shelf face flat on bed (`Z = 0`) — zero supports.
- **Open questions:**
- Verify vertical height / clearance under coupler (`5×8 mm`) on user's printer.

## 9. Acceptance Checks (Target Rebuild vs. Source STL)

| Check | Target Value | Allowed Tolerance |
|---|---|---|
| Bounding box (`ΔX × ΔY × ΔZ`) | `79.00 × 64.00 × 25.00 mm` | `±0.05 mm` per axis |
| Volume | `19,256.1 mm³` | `±1.0%` (`19,063.5..19,448.7 mm³`) |
| Primary holes / bores | `Y` (-32.50, 15.00) Ø5.30, `Y` (32.50, 15.00) Ø5.30, `Z` (-15.50, -15.50) Ø3.30, `Z` (-15.50, 15.50) Ø3.30, `Z` (-0.00, -0.00) Ø22.20, `Z` (15.50, -15.50) Ø3.30 | Center `±0.05 mm`, Ø `±0.05 mm` |
| Max surface deviation vs. STL | `original/tech2c/stl/Z_Motor_v1.1.stl` | **`≤ 0.10 mm`** (95th pct `≤ 0.05 mm`; excl. intentional bug-fixes like non-manifold repair) |
| Watertightness | Single closed solid | `closed = true`, `0` non-manifold edges |

*Self-test note:* Primary envelope, plane heights, bore diameters, centers, and cross-section profile are fully specified across Sections 3–5 and both embedded images. Minor decorative corner radii `< 1.5 mm` not flagged in §5.2 should be matched visually against the Top/Front/Side drawings (`images/Z_Motor_v1.1_drawing.png`) and verified by the `≤ 0.10 mm` surface-deviation check.
