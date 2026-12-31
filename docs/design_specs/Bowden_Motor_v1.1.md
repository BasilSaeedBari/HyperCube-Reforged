# HE-005 — `Bowden_Motor_v1.1` Design Spec

> **Status / Qty:** `0 (legacy superseded — mesh-only, **NON-WATERTIGHT**)` | **Source STL:** `original/tech2c/stl/Bowden_Motor_v1.1.stl` | **Existing `.sc` counterpart:** `*(none — mesh-only)*` | **Tag baseline:** `STL` (measured by `Vernier` via `trimesh`)

> [!WARNING]
> **Non-watertight mesh:** `watertight = False`, `4` non-manifold edges across `4` shell(s). Do not rely on raw boolean conversion — remodel cleanly from the measured dimensions below.

---

## 1. Purpose, Location & Mating Hardware

- **Purpose:** Classic HyperCube printed Bowden extruder housing with **built-in printed PC4/M10 coupler threads** on both filament ports. Superseded on user's printer by `2020_Extruder_Motor_Mount.stl` + Creality MK8 Metal Extruder.
- **Location in printer:** Tech2C original Bowden extruder frame mount.
- **Mating parts & hardware:**
- `NEMA 17`
- `Bowden_Idler`
- `Bowden_Knob`
- **Inferred / unconfirmed details:** **Non-watertight mesh** (`4` non-manifold edges) — repair or remodel cleanly before any boolean use.

## 2. Source Metadata & Coordinate Frame

| Field | Value | Source |
|---|---|---|
| Source file | `original/tech2c/stl/Bowden_Motor_v1.1.stl` | `STL` |
| SHA-256 | `ad5fe91bce4f89921f9743d1b2d25dd8e3fe42c994f4d10d9a65807e2e0db132` | `STL` |
| Licence | unknown — verify upstream Tech2C (Thingiverse 1752766) | `DIM` |
| Units | `mm` (verified vs. standard fasteners / rods / 2020) | `STD`/`STL` |
| Origin | `[0, 0, 0]` = native STL coordinate origin (bbox min `[69.00, 76.50, 0.00]` mm) | `STL` |
| Axes | Right-handed (`+X`, `+Y`, `+Z` as stored in STL; print bed rests at `Z = 0.00 mm`) | `STL` |
| Converted-mesh `.sc` | `*(none — mesh-only)*` (`0` user parameters if converted mesh) | `CAD` |

## 3. Global Mesh Properties

| Property | Measured Value | Source |
|---|---|---|
| Bounding box min (`X, Y, Z`) | `[69.00, 76.50, 0.00] mm` | `STL` |
| Bounding box max (`X, Y, Z`) | `[131.00, 123.50, 16.00] mm` | `STL` |
| Extents (`ΔX × ΔY × ΔZ`) | **`62.00 × 47.00 × 16.00 mm`** | `STL` |
| Volume | **`15,220.6 mm³`** (`15.22 cm³`) | `STL` |
| Surface area | `9,799.5 mm²` | `STL` |
| Center of mass | `[100.47, 98.96, 6.52] mm` | `STL` |
| Triangles / vertices | `16,208` tris / `8,076` verts | `STL` |
| Shells / Euler | `4` shell(s) / Euler `-24` | `STL` |
| Watertight / non-manifold edges | **`False`** / `4` non-manifold edges | `STL` |

## 4. Dimensioned Drawings & Isometric Views

![Dimensioned Top, Front, Side and Section A-A drawing of Bowden_Motor_v1.1](images/Bowden_Motor_v1.1_drawing.png)

![Solid shaded dual-angle isometric views of Bowden_Motor_v1.1](images/Bowden_Motor_v1.1_iso.png)

## 5. Measured Features (Every Detected Loop, Cradle, Wall & Chamfer)

### 5.1 Holes, Hex Nut Traps & Slots / Pockets (Dense Orthogonal Slicing)

| ID | Type | Axis | Center (mm) | Measured Size | Depth & Span (mm) | Thru/Blind | Likely Design Intent (Tag) | Source |
|---|---|---|---|---|---|---|---|---|
| `F1` | Slot / pocket / inner loop | `X` | Y=`102.50`, Z=`3.00` | `28.43 × 6.00` mm | `0.50` (`83.24..83.74`) | Blind / internal | M3 SHCS head / M3 nut pocket / 6 mm boss (`EST`) | `STL` |
| `F2` | Slot / pocket / inner loop | `X` | Y=`102.50`, Z=`3.00` | `27.92 × 6.00` mm | `1.25` (`84.24..85.49`) | Blind / internal | M3 SHCS head / M3 nut pocket / 6 mm boss (`EST`) | `STL` |
| `F3` | Slot / pocket / inner loop | `X` | Y=`102.50`, Z=`3.00` | `27.74 × 6.00` mm | `0.75` (`115.01..115.76`) | Blind / internal | M3 SHCS head / M3 nut pocket / 6 mm boss (`EST`) | `STL` |
| `F4` | Circular hole/bore | `X` | Y=`107.25`, Z=`8.50` | Ø`4.39` mm | `7.76` (`85.49..93.24`) | Blind / internal | M4 clearance (4.3–4.5 mm) (`STD`) | `STL` |
| `F5` | Circular hole/bore | `X` | Y=`107.25`, Z=`8.50` | Ø`2.50` mm | `2.00` (`93.24..95.25`) | Blind / internal | Verify mating feature (`UNKNOWN`) | `STL` |
| `F6` | Circular hole/bore | `Y` | X=`74.00`, Z=`8.00` | Ø`5.30` mm | `4.98` (`76.50..81.48`) | Blind / internal | M5 clearance (5.3–5.5 mm) (`STD`) | `STL` |
| `F7` | Slot / pocket / inner loop | `Y` | X=`81.96`, Z=`2.50` | `5.92 × 1.00` mm | `1.25` (`113.26..114.52`) | Blind / internal | Verify mating feature (`UNKNOWN`) | `STL` |
| `F8` | Slot / pocket / inner loop | `Y` | X=`84.00`, Z=`3.00` | `10.01 × 6.00` mm | `5.51` (`100.50..106.01`) | Blind / internal | M3 SHCS head / M3 nut pocket / 6 mm boss (`EST`) | `STL` |
| `F9` | Slot / pocket / inner loop | `Y` | X=`84.98`, Z=`3.00` | `11.96 × 6.00` mm | `1.00` (`108.51..109.51`) | Blind / internal | M3 SHCS head / M3 nut pocket / 6 mm boss (`EST`) | `STL` |
| `F10` | Slot / pocket / inner loop | `Y` | X=`85.96`, Z=`3.00` | `13.92 × 6.00` mm | `1.00` (`110.76..111.76`) | Blind / internal | M3 SHCS head / M3 nut pocket / 6 mm boss (`EST`) | `STL` |
| `F11` | Slot / pocket / inner loop | `Y` | X=`87.37`, Z=`4.68` | `16.73 × 5.36` mm | `1.50` (`106.51..108.01`) | Blind / internal | M5 clearance (5.3–5.5 mm) (`STD`) | `STL` |
| `F12` | Slot / pocket / inner loop | `Y` | X=`112.56`, Z=`4.66` | `16.88 × 5.31` mm | `1.00` (`106.51..107.51`) | Blind / internal | M5 clearance (5.3–5.5 mm) (`STD`) | `STL` |
| `F13` | Slot / pocket / inner loop | `Y` | X=`114.24`, Z=`3.00` | `13.52 × 6.00` mm | `0.50` (`110.51..111.01`) | Blind / internal | M3 SHCS head / M3 nut pocket / 6 mm boss (`EST`) | `STL` |
| `F14` | Slot / pocket / inner loop | `Y` | X=`114.62`, Z=`3.00` | `12.77 × 6.00` mm | `0.50` (`109.76..110.26`) | Blind / internal | M3 SHCS head / M3 nut pocket / 6 mm boss (`EST`) | `STL` |
| `F15` | Slot / pocket / inner loop | `Y` | X=`114.98`, Z=`3.00` | `12.05 × 6.00` mm | `0.75` (`108.76..109.51`) | Blind / internal | M3 SHCS head / M3 nut pocket / 6 mm boss (`EST`) | `STL` |
| `F16` | Slot / pocket / inner loop | `Y` | X=`115.98`, Z=`3.00` | `10.04 × 6.00` mm | `2.50` (`103.25..105.76`) | Blind / internal | M3 SHCS head / M3 nut pocket / 6 mm boss (`EST`) | `STL` |
| `F17` | Circular hole/bore | `Y` | X=`126.00`, Z=`8.00` | Ø`5.30` mm | `4.98` (`76.50..81.48`) | Blind / internal | M5 clearance (5.3–5.5 mm) (`STD`) | `STL` |
| `F18` | Slot / pocket / inner loop | `Z` | X=`79.69`, Y=`107.25` | `0.45 × 2.71` mm | `0.25` (`3.49..3.74`) | Blind / internal | Verify mating feature (`UNKNOWN`) | `STL` |
| `F19` | Slot / pocket / inner loop | `Z` | X=`80.69`, Y=`107.25` | `0.45 × 2.70` mm | `0.25` (`3.49..3.74`) | Blind / internal | Verify mating feature (`UNKNOWN`) | `STL` |
| `F20` | Slot / pocket / inner loop | `Z` | X=`81.69`, Y=`107.25` | `0.45 × 2.71` mm | `0.25` (`3.49..3.74`) | Blind / internal | Verify mating feature (`UNKNOWN`) | `STL` |
| `F21` | Slot / pocket / inner loop | `Z` | X=`82.69`, Y=`107.25` | `0.45 × 2.71` mm | `0.25` (`3.49..3.74`) | Blind / internal | Verify mating feature (`UNKNOWN`) | `STL` |
| `F22` | Slot / pocket / inner loop | `Z` | X=`83.69`, Y=`107.25` | `0.45 × 2.71` mm | `0.25` (`3.49..3.74`) | Blind / internal | Verify mating feature (`UNKNOWN`) | `STL` |
| `F23` | Circular hole/bore | `Z` | X=`84.50`, Y=`87.00` | Ø`3.30` mm | `3.51` (`0.23..3.74`) | Blind / internal | M3 clearance (3.2–3.4 mm) (`STD`) | `STL` |
| `F24` | Circular hole/bore | `Z` | X=`84.50`, Y=`118.00` | Ø`3.31` mm | `3.26` (`0.23..3.49`) | Blind / internal | M3 clearance (3.2–3.4 mm) (`STD`) | `STL` |
| `F25` | Slot / pocket / inner loop | `Z` | X=`84.69`, Y=`107.25` | `0.46 × 2.70` mm | `0.25` (`3.49..3.74`) | Blind / internal | Verify mating feature (`UNKNOWN`) | `STL` |
| `F26` | Slot / pocket / inner loop | `Z` | X=`110.62`, Y=`117.82` | `5.75 × 2.75` mm | `0.75` (`5.99..6.75`) | Blind / internal | Verify mating feature (`UNKNOWN`) | `STL` |
| `F27` | Slot / pocket / inner loop | `Z` | X=`114.84`, Y=`107.25` | `0.68 × 4.11` mm | `0.25` (`3.74..3.99`) | Blind / internal | Verify mating feature (`UNKNOWN`) | `STL` |
| `F28` | Circular hole/bore | `Z` | X=`115.50`, Y=`87.00` | Ø`3.30` mm | `3.51` (`0.23..3.74`) | Blind / internal | M3 clearance (3.2–3.4 mm) (`STD`) | `STL` |
| `F29` | Circular hole/bore | `Z` | X=`115.50`, Y=`118.00` | Ø`3.30` mm | `3.51` (`0.23..3.74`) | Blind / internal | M3 clearance (3.2–3.4 mm) (`STD`) | `STL` |
| `F30` | Slot / pocket / inner loop | `Z` | X=`115.81`, Y=`107.25` | `0.74 × 4.11` mm | `0.25` (`3.74..3.99`) | Blind / internal | Verify mating feature (`UNKNOWN`) | `STL` |
| `F31` | Slot / pocket / inner loop | `Z` | X=`116.81`, Y=`107.25` | `0.74 × 4.11` mm | `0.25` (`3.74..3.99`) | Blind / internal | Verify mating feature (`UNKNOWN`) | `STL` |
| `F32` | Slot / pocket / inner loop | `Z` | X=`117.81`, Y=`107.25` | `0.75 × 4.11` mm | `0.25` (`3.74..3.99`) | Blind / internal | Verify mating feature (`UNKNOWN`) | `STL` |
| `F33` | Slot / pocket / inner loop | `Z` | X=`118.81`, Y=`107.25` | `0.74 × 4.10` mm | `0.25` (`3.74..3.99`) | Blind / internal | Verify mating feature (`UNKNOWN`) | `STL` |
| `F34` | Slot / pocket / inner loop | `Z` | X=`119.81`, Y=`107.25` | `0.74 × 4.11` mm | `0.25` (`3.74..3.99`) | Blind / internal | Verify mating feature (`UNKNOWN`) | `STL` |

### Concentric Stepped Feature Stacks

- Axis `X` at Y=`107.25`, Z=`8.50`: circle `4.39` (`85.49..93.24`, d=`7.76`) → circle `2.50` (`93.24..95.25`, d=`2.00`)

### 5.2 Partial Cylindrical Cradles, Rod Seats & Large Fillets

| ID | Surface | Axis | Center (mm) | Measured Ø (R) | Axial Span (mm) | Coverage | Fit RMSE | Source |
|---|---|---|---|---|---|---|---|---|
| `C1` | Concave cradle/bore | `Z` | X=`100.00`, Y=`102.50` | Ø`22.30` (`R=11.15`) | `5.60` (`0.40..6.00`) | `80.6°` | `0.000` | `STL` |
| `C2` | Concave cradle/bore | `Z` | X=`100.00`, Y=`102.50` | Ø`22.30` (`R=11.15`) | `5.60` (`0.40..6.00`) | `80.6°` | `0.000` | `STL` |
| `C3` | Concave cradle/bore | `Z` | X=`115.50`, Y=`118.00` | Ø`3.30` (`R=1.65`) | `10.00` (`6.00..16.00`) | `174.5°` | `0.000` | `STL` |
| `C4` | Concave cradle/bore | `X` | Y=`96.50`, Z=`10.00` | Ø`8.00` (`R=4.00`) | `10.00` (`111.00..121.00`) | `78.8°` | `0.000` | `STL` |
| `C5` | Concave cradle/bore | `X` | Y=`96.50`, Z=`10.00` | Ø`8.00` (`R=4.00`) | `10.00` (`79.00..89.00`) | `78.8°` | `0.000` | `STL` |
| `C6` | Concave cradle/bore | `Z` | X=`84.50`, Y=`118.00` | Ø`3.30` (`R=1.65`) | `7.50` (`8.50..16.00`) | `174.5°` | `0.000` | `STL` |
| `C7` | Concave cradle/bore | `Z` | X=`115.50`, Y=`118.00` | Ø`3.30` (`R=1.65`) | `5.60` (`0.40..6.00`) | `174.5°` | `0.000` | `STL` |
| `C8` | Concave cradle/bore | `Z` | X=`84.50`, Y=`87.00` | Ø`3.30` (`R=1.65`) | `5.60` (`0.40..6.00`) | `174.5°` | `0.000` | `STL` |
| `C9` | Concave cradle/bore | `Z` | X=`115.50`, Y=`87.00` | Ø`3.30` (`R=1.65`) | `5.60` (`0.40..6.00`) | `174.5°` | `0.000` | `STL` |
| `C10` | Concave cradle/bore | `Y` | X=`110.62`, Z=`8.50` | Ø`3.30` (`R=1.65`) | `5.00` (`111.45..116.45`) | `174.5°` | `0.000` | `STL` |

### 5.3 Major Axis-Aligned Planar Faces (Walls, Flanges & Steps)

| Facing | Plane Coordinate | Area | Bounding Span (mm) | Source |
|---|---|---|---|---|
| `+X` | `X = 121.00` mm | `353.4` mm² | `X[121.0..121.0] Y[81.5..118.5] Z[0.4..16.0]` | `STL` |
| `+X` | `X = 114.50` mm | `70.8` mm² | `X[114.5..114.5] Y[102.2..111.8] Z[3.8..13.5]` | `STL` |
| `+X` | `X = 131.00` mm | `48.0` mm² | `X[131.0..131.0] Y[76.5..81.5] Z[0.4..10.0]` | `STL` |
| `-X` | `X = 79.00` mm | `327.3` mm² | `X[79.0..79.0] Y[81.5..118.5] Z[0.4..16.0]` | `STL` |
| `-X` | `X = 106.85` mm | `98.9` mm² | `X[106.8..106.8] Y[111.3..123.5] Z[0.4..11.1]` | `STL` |
| `-X` | `X = 85.50` mm | `72.7` mm² | `X[85.5..85.5] Y[102.2..111.8] Z[3.5..13.2]` | `STL` |
| `+Y` | `Y = 81.50` mm | `615.2` mm² | `X[69.0..131.0] Y[81.5..81.5] Z[0.4..15.0]` | `STL` |
| `+Y` | `Y = 121.00` mm | `117.8` mm² | `X[106.8..118.5] Y[121.0..121.0] Z[3.4..16.0]` | `STL` |
| `+Y` | `Y = 113.25` mm | `101.9` mm² | `X[79.0..93.2] Y[113.2..113.2] Z[3.0..16.0]` | `STL` |
| `-Y` | `Y = 76.50` mm | `850.4` mm² | `X[69.0..131.0] Y[76.5..76.5] Z[0.4..15.0]` | `STL` |
| `-Y` | `Y = 100.50` mm | `102.3` mm² | `X[79.0..121.0] Y[100.5..100.5] Z[2.0..11.0]` | `STL` |
| `-Y` | `Y = 119.20` mm | `35.0` mm² | `X[107.7..113.5] Y[119.2..119.2] Z[5.2..16.0]` | `STL` |
| `+Z` | `Z = 6.00` mm | `904.4` mm² | `X[79.0..121.0] Y[81.5..121.0] Z[6.0..6.0]` | `STL` |
| `+Z` | `Z = 15.00` mm | `260.0` mm² | `X[74.0..126.0] Y[76.5..81.5] Z[15.0..15.0]` | `STL` |
| `+Z` | `Z = 16.00` mm | `259.4` mm² | `X[79.0..121.0] Y[105.5..121.2] Z[16.0..16.0]` | `STL` |
| `-Z` | `Z = -0.00` mm | `1341.9` mm² | `X[69.4..130.6] Y[76.9..123.1] Z[0.0..0.0]` | `STL` |
| `-Z` | `Z = 2.00` mm | `190.8` mm² | `X[79.0..121.0] Y[100.5..114.5] Z[2.0..2.0]` | `STL` |
| `-Z` | `Z = 6.00` mm | `127.8` mm² | `X[79.0..121.0] Y[96.5..121.0] Z[6.0..6.0]` | `STL` |

### 5.4 Major Angled Planar Faces (Chamfers, Gussets & Ramps)

| Center (X, Y, Z mm) | Unit Normal | Angle from Z | Area | Source |
|---|---|---|---|---|
| `110.28, 108.48, 4.04` | `[-0.415, 0.197, -0.888]` | `27.3°` | `122.3` mm² | `STL` |
| `89.90, 108.13, 4.05` | `[0.415, 0.197, -0.888]` | `27.3°` | `115.5` mm² | `STL` |
| `107.96, 102.43, 8.73` | `[-0.539, -0.842, 0.0]` | `90.0°` | `89.7` mm² | `STL` |
| `92.04, 102.43, 8.73` | `[0.539, -0.842, 0.0]` | `90.0°` | `89.7` mm² | `STL` |
| `108.10, 109.32, 13.31` | `[-0.674, 0.32, 0.666]` | `48.2°` | `85.3` mm² | `STL` |
| `83.08, 116.77, 8.91` | `[-0.0, 0.707, -0.707]` | `45.0°` | `74.4` mm² | `STL` |
| `92.18, 108.61, 13.37` | `[0.674, 0.32, 0.666]` | `48.2°` | `73.9` mm² | `STL` |
| `119.35, 120.15, 7.18` | `[0.707, 0.707, 0.0]` | `90.0°` | `65.8` mm² | `STL` |

## 6. Reference Photos

- [`references/photos/tech2c_original/bowden_drive.jpg`](../../references/photos/tech2c_original/bowden_drive.jpg)

## 7. Suggested SolidCraft Modelling Order & Editable Parameters

### Modelling Order
1. Recreate solid body without internal STL defects: NEMA 17 flange + 2020 mounting plate + filament guide path + standard `M6`/`M10` tapped or heat-set coupler bosses (replace fragile raw STL threads!).

### Recommended Editable Parameters (for Parametric Rebuild / Web Configurator)
- `filament_d` (`1.75 mm`)
- `coupler_thread` (`M6` / `M10`)
- `motor_pitch` (`31.0 mm`)

## 8. Critical Fits, Print Orientation & Open Questions

- **Critical fits:** Check non-manifold edges (`nm=4`) around the internal thread/filament intersections.
- **Print orientation:** Flat rail-mount face on bed.
- **Open questions:**
- Low priority — superseded by metal MK8 extruder (`HE-005-ALT`).

## 9. Acceptance Checks (Target Rebuild vs. Source STL)

| Check | Target Value | Allowed Tolerance |
|---|---|---|
| Bounding box (`ΔX × ΔY × ΔZ`) | `62.00 × 47.00 × 16.00 mm` | `±0.05 mm` per axis |
| Volume | `15,220.6 mm³` | `±1.0%` (`15,068.4..15,372.8 mm³`) |
| Primary holes / bores | `X` (107.25, 8.50) Ø4.39, `X` (107.25, 8.50) Ø2.50, `Y` (74.00, 8.00) Ø5.30, `Y` (126.00, 8.00) Ø5.30, `Z` (84.50, 87.00) Ø3.30, `Z` (84.50, 118.00) Ø3.31 | Center `±0.05 mm`, Ø `±0.05 mm` |
| Max surface deviation vs. STL | `original/tech2c/stl/Bowden_Motor_v1.1.stl` | **`≤ 0.10 mm`** (95th pct `≤ 0.05 mm`; excl. intentional bug-fixes like non-manifold repair) |
| Watertightness | Single closed solid | `closed = true`, `0` non-manifold edges |

*Self-test note:* Primary envelope, plane heights, bore diameters, centers, and cross-section profile are fully specified across Sections 3–5 and both embedded images. Minor decorative corner radii `< 1.5 mm` not flagged in §5.2 should be matched visually against the Top/Front/Side drawings (`images/Bowden_Motor_v1.1_drawing.png`) and verified by the `≤ 0.10 mm` surface-deviation check.
