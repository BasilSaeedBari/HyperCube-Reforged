# HE-005-ALT — `2020_Extruder_Motor_Mount` Design Spec

> **Status / Qty:** `1 (active)` | **Source STL:** `original/community/2020_Extruder_Motor_Mount.stl` | **Existing `.sc` counterpart:** `cad/as_built/printed_parts/2020_Extruder_Motor_Mount.sc` | **Tag baseline:** `STL` (measured by `Vernier` via `trimesh`)

---

## 1. Purpose, Location & Mating Hardware

- **Purpose:** Mounts the Bowden NEMA 17 extruder stepper + Creality MK8 metal extruder directly to a 2020 T-slot rail.
- **Location in printer:** Rear-right 2020 vertical column (`+X` outer face, centered around `Z = 205 mm EST`).
- **Mating parts & hardware:**
- `Rail_2020_Z:4` (`2× M5×8` + T-nuts, `66.00 mm` pitch)
- `NEMA 17` (`4× M3`, `31×31 mm` pitch, `Ø22.2 mm` pilot)
- `MK8 Metal Extruder` (shaft faces outward `+X`)
- **Inferred / unconfirmed details:** Confirmed pink part on user's printer (`9.29.15 PM (1).jpeg`); vertical Z (`205 mm`) is `EST`.

## 2. Source Metadata & Coordinate Frame

| Field | Value | Source |
|---|---|---|
| Source file | `original/community/2020_Extruder_Motor_Mount.stl` | `STL` |
| SHA-256 | `e9639864ee50aa7cea38aeb2ca3504bffdc6b191cf01df25b9749d8d8ee53640` | `STL` |
| Licence | unknown — verify upstream source | `DIM` |
| Units | `mm` (verified vs. standard fasteners / rods / 2020) | `STD`/`STL` |
| Origin | `[0, 0, 0]` = native STL coordinate origin (bbox min `[-43.00, -39.00, -3.00]` mm) | `STL` |
| Axes | Right-handed (`+X`, `+Y`, `+Z` as stored in STL; print bed rests at `Z = -3.00 mm`) | `STL` |
| Converted-mesh `.sc` | `cad/as_built/printed_parts/2020_Extruder_Motor_Mount.sc` (`0` user parameters if converted mesh) | `CAD` |

## 3. Global Mesh Properties

| Property | Measured Value | Source |
|---|---|---|
| Bounding box min (`X, Y, Z`) | `[-43.00, -39.00, -3.00] mm` | `STL` |
| Bounding box max (`X, Y, Z`) | `[43.00, 2.00, 42.00] mm` | `STL` |
| Extents (`ΔX × ΔY × ΔZ`) | **`86.00 × 41.00 × 45.00 mm`** | `STL` |
| Volume | **`11,838.3 mm³`** (`11.84 cm³`) | `STL` |
| Surface area | `12,005.6 mm²` | `STL` |
| Center of mass | `[0.00, -10.97, 5.86] mm` | `STL` |
| Triangles / vertices | `6,908` tris / `3,442` verts | `STL` |
| Shells / Euler | `1` shell(s) / Euler `-12` | `STL` |
| Watertight / non-manifold edges | **`True`** / `0` non-manifold edges | `STL` |

## 4. Dimensioned Drawings & Isometric Views

![Dimensioned Top, Front, Side and Section A-A drawing of 2020_Extruder_Motor_Mount](images/2020_Extruder_Motor_Mount_drawing.png)

![Solid shaded dual-angle isometric views of 2020_Extruder_Motor_Mount](images/2020_Extruder_Motor_Mount_iso.png)

## 5. Measured Features (Every Detected Loop, Cradle, Wall & Chamfer)

### 5.1 Holes, Hex Nut Traps & Slots / Pockets (Dense Orthogonal Slicing)

| ID | Type | Axis | Center (mm) | Measured Size | Depth & Span (mm) | Thru/Blind | Likely Design Intent (Tag) | Source |
|---|---|---|---|---|---|---|---|---|
| `F1` | Circular hole/bore | `Y` | X=`-15.50`, Z=`6.00` | Ø`3.19` mm | `1.00` (`0.77..1.77`) | Blind / internal | M3 clearance (3.2–3.4 mm) (`STD`) | `STL` |
| `F2` | Circular hole/bore | `Y` | X=`-15.50`, Z=`37.00` | Ø`3.19` mm | `1.00` (`0.77..1.77`) | Blind / internal | M3 clearance (3.2–3.4 mm) (`STD`) | `STL` |
| `F3` | Circular hole/bore | `Y` | X=`-0.00`, Z=`21.50` | Ø`23.11` mm | `1.00` (`0.77..1.77`) | Blind / internal | Verify mating feature (`UNKNOWN`) | `STL` |
| `F4` | Circular hole/bore | `Y` | X=`15.50`, Z=`6.00` | Ø`3.19` mm | `1.00` (`0.77..1.77`) | Blind / internal | M3 clearance (3.2–3.4 mm) (`STD`) | `STL` |
| `F5` | Circular hole/bore | `Y` | X=`15.50`, Z=`37.00` | Ø`3.19` mm | `1.00` (`0.77..1.77`) | Blind / internal | M3 clearance (3.2–3.4 mm) (`STD`) | `STL` |
| `F6` | Circular hole/bore | `Z` | X=`-33.00`, Y=`-8.00` | Ø`5.19` mm | `2.98` (`-3.00..-0.02`) | Blind / internal | M5 clearance (5.3–5.5 mm) (`STD`) | `STL` |
| `F7` | Circular hole/bore | `Z` | X=`33.00`, Y=`-8.00` | Ø`5.19` mm | `2.98` (`-3.00..-0.02`) | Blind / internal | M5 clearance (5.3–5.5 mm) (`STD`) | `STL` |

### 5.2 Partial Cylindrical Cradles, Rod Seats & Large Fillets

| ID | Surface | Axis | Center (mm) | Measured Ø (R) | Axial Span (mm) | Coverage | Fit RMSE | Source |
|---|---|---|---|---|---|---|---|---|
| `C1` | Convex boss/fillet | `Z` | X=`-21.50`, Y=`0.50` | Ø`3.00` (`R=1.50`) | `42.00` (`0.00..42.00`) | `90.0°` | `0.000` | `STL` |
| `C2` | Convex boss/fillet | `Z` | X=`21.50`, Y=`0.50` | Ø`3.00` (`R=1.50`) | `42.00` (`0.00..42.00`) | `90.0°` | `0.000` | `STL` |

### 5.3 Major Axis-Aligned Planar Faces (Walls, Flanges & Steps)

| Facing | Plane Coordinate | Area | Bounding Span (mm) | Source |
|---|---|---|---|---|
| `+X` | `X = 23.00` mm | `865.0` mm² | `X[23.0..23.0] Y[-38.2..0.5] Z[-2.5..40.4]` | `STL` |
| `+X` | `X = -21.50` mm | `796.1` mm² | `X[-21.5..-21.5] Y[-38.2..0.0] Z[0.0..39.9]` | `STL` |
| `+X` | `X = -9.00` mm | `28.8` mm² | `X[-9.0..-9.0] Y[-38.2..-26.8] Z[-2.5..0.0]` | `STL` |
| `-X` | `X = -23.00` mm | `865.0` mm² | `X[-23.0..-23.0] Y[-38.2..0.5] Z[-2.5..40.4]` | `STL` |
| `-X` | `X = 21.50` mm | `796.1` mm² | `X[21.5..21.5] Y[-38.2..0.0] Z[0.0..39.9]` | `STL` |
| `-X` | `X = 9.00` mm | `28.8` mm² | `X[9.0..9.0] Y[-38.2..-26.8] Z[-2.5..0.0]` | `STL` |
| `+Y` | `Y = 2.00` mm | `1460.3` mm² | `X[-38.0..38.0] Y[2.0..2.0] Z[-2.5..42.0]` | `STL` |
| `-Y` | `Y = 0.50` mm | `1207.9` mm² | `X[-21.7..21.7] Y[0.5..0.5] Z[0.0..41.5]` | `STL` |
| `-Y` | `Y = -18.00` mm | `71.2` mm² | `X[-38.0..38.0] Y[-18.0..-18.0] Z[-2.5..0.0]` | `STL` |
| `-Y` | `Y = -39.00` mm | `62.5` mm² | `X[-22.2..22.2] Y[-39.0..-39.0] Z[-2.5..0.0]` | `STL` |
| `+Z` | `Z = 0.00` mm | `2202.0` mm² | `X[-43.0..43.0] Y[-39.0..2.0] Z[0.0..0.0]` | `STL` |
| `+Z` | `Z = 42.00` mm | `44.9` mm² | `X[-22.8..22.8] Y[1.0..2.0] Z[42.0..42.0]` | `STL` |
| `-Z` | `Z = -3.00` mm | `2254.6` mm² | `X[-42.5..42.5] Y[-38.5..1.5] Z[-3.0..-3.0]` | `STL` |

### 5.4 Major Angled Planar Faces (Chamfers, Gussets & Ramps)

| Center (X, Y, Z mm) | Unit Normal | Angle from Z | Area | Source |
|---|---|---|---|---|
| `0.00, 1.75, -2.75` | `[0.0, 0.707, -0.707]` | `45.0°` | `53.7` mm² | `STL` |
| `-0.00, 0.75, 41.75` | `[-0.0, -0.707, 0.707]` | `45.0°` | `31.5` mm² | `STL` |
| `0.00, -17.75, -2.75` | `[0.0, -0.707, -0.707]` | `45.0°` | `20.2` mm² | `STL` |
| `0.00, -38.75, -2.75` | `[-0.0, -0.707, -0.707]` | `45.0°` | `18.2` mm² | `STL` |

## 6. Reference Photos

- [`references/photos/my_printer/WhatsApp Image 2026-12-29 at 9.29.15 PM (1).jpeg`](../../references/photos/my_printer/WhatsApp%20Image%202026-12-29%20at%209.29.15%20PM%20%281%29.jpeg)

## 7. Suggested SolidCraft Modelling Order & Editable Parameters

### Modelling Order
1. Horizontal 2020 mounting flange (`86.0 × 20.0 mm` base w/ rounded ear ends + front clearance notch) with `2× M5` holes.
2. Vertical NEMA 17 faceplate (`41.0 × 45.0 mm`, `~4 mm` thick) perpendicular to flange with `Ø22–23 mm` pilot bore + `4× M3` holes (`31 × 31 mm`).
3. Two triangular side gusset ribs spanning from flange front edges to faceplate top corners (as clearly seen in the shaded iso render!).

### Recommended Editable Parameters (for Parametric Rebuild / Web Configurator)
- `mount_pitch` (`66.00 mm`) — M5 rail bolts
- `motor_pitch` (`31.00 mm`), `pilot_d` (`22.5–23.0 mm`)
- `gusset_t` (`~3–4 mm`) — side stiffener thickness
- `flange_notch_w/d` — clearance cutout

## 8. Critical Fits, Print Orientation & Open Questions

- **Critical fits:** `M5×8` clears T-slot floor (do not use `M5×10` if flange is thin!).
- **Print orientation:** 2020 mounting base flat on build plate; vertical motor plate + gussets print cleanly without supports.
- **Open questions:**
- Measure exact physical vertical mounting Z on rear-right column (`205 mm EST`).
- Record upstream Thingiverse source & license if redistributing.

## 9. Acceptance Checks (Target Rebuild vs. Source STL)

| Check | Target Value | Allowed Tolerance |
|---|---|---|
| Bounding box (`ΔX × ΔY × ΔZ`) | `86.00 × 41.00 × 45.00 mm` | `±0.05 mm` per axis |
| Volume | `11,838.3 mm³` | `±1.0%` (`11,719.9..11,956.7 mm³`) |
| Primary holes / bores | `Y` (-15.50, 6.00) Ø3.19, `Y` (-15.50, 37.00) Ø3.19, `Y` (-0.00, 21.50) Ø23.11, `Y` (15.50, 6.00) Ø3.19, `Y` (15.50, 37.00) Ø3.19, `Z` (-33.00, -8.00) Ø5.19 | Center `±0.05 mm`, Ø `±0.05 mm` |
| Max surface deviation vs. STL | `original/community/2020_Extruder_Motor_Mount.stl` | **`≤ 0.10 mm`** (95th pct `≤ 0.05 mm`; excl. intentional bug-fixes like non-manifold repair) |
| Watertightness | Single closed solid | `closed = true`, `0` non-manifold edges |

*Self-test note:* Primary envelope, plane heights, bore diameters, centers, and cross-section profile are fully specified across Sections 3–5 and both embedded images. Minor decorative corner radii `< 1.5 mm` not flagged in §5.2 should be matched visually against the Top/Front/Side drawings (`images/2020_Extruder_Motor_Mount_drawing.png`) and verified by the `≤ 0.10 mm` surface-deviation check.
