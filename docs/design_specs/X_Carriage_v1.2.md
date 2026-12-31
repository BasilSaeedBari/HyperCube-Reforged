# XY-009 — `X_Carriage_v1.2` Design Spec

> **Status / Qty:** `1 (active)` | **Source STL:** `original/tech2c/stl/X_Carriage_v1.2.stl` | **Existing `.sc` counterpart:** `cad/as_built/printed_parts/X_Carriage_v1.2.sc` | **Tag baseline:** `STL` (measured by `Vernier` via `trimesh`)

---

## 1. Purpose, Location & Mating Hardware

- **Purpose:** Mounts the E3D V6 hotend bracket (`E3D_mount_v1.1`), linear bearings (`4× LM8UU` on physical printer; Tech2C original used `2× Dual_bushing_holder`), CoreXY belt clamp (`X_Carriage_beltclamp`), zip-tied right-hand belt loop, and optional X-endstop PCB.
- **Location in printer:** Moving X-axis toolhead carriage riding on the two vertical-stacked 8 mm X smooth rods (`51.50 mm` center pitch, `Z_hi = 307.75 mm`, `Z_lo = 256.25 mm`).
- **Mating parts & hardware:**
- `X_Carriage_beltclamp` (3× M3×10 at `X = −25.0`, `Y = −13.25 / 0 / +13.25`)
- `E3D_mount_v1.1` (4× M3 on `17.0 × 19.0 mm` pattern, `X = ±8.5`, `Y = ±9.5`)
- `4× LM8UU` (`Ø15 × 24 mm`, as-built) or `2× Dual_bushing_holder` (`15 × 40 mm`, Tech2C original) in cradles at `Y = ±25.75`
- Optional X-endstop PCB (3× Ø3.0 tabs on `+X` edge — **not installed** on user's printer per `9.29.24 PM.jpeg`)
- **Inferred / unconfirmed details:** Inferred: `4× LM8UU` vs `2× Dual_bushing_holder` (not directly visible behind `E3D_mount_v1.1` in `9.29.24 PM.jpeg`; assembly uses `4× LM8UU`). Central `Ø6.5/Ø3.3` holes at `X=0, Y=±14.5` are optional bushing-retention holes (`EST`).

## 2. Source Metadata & Coordinate Frame

| Field | Value | Source |
|---|---|---|
| Source file | `original/tech2c/stl/X_Carriage_v1.2.stl` | `STL` |
| SHA-256 | `3583be97d317f611ecbda3e06ab2aad053168518cd6acadd0c9d9458e24c5ee1` | `STL` |
| Licence | unknown — verify upstream Tech2C (Thingiverse 1752766) | `DIM` |
| Units | `mm` (verified vs. standard fasteners / rods / 2020) | `STD`/`STL` |
| Origin | `[0, 0, 0]` = native STL coordinate origin (bbox min `[-28.00, -40.00, 0.00]` mm) | `STL` |
| Axes | Right-handed (`+X`, `+Y`, `+Z` as stored in STL; print bed rests at `Z = 0.00 mm`) | `STL` |
| Converted-mesh `.sc` | `cad/as_built/printed_parts/X_Carriage_v1.2.sc` (`0` user parameters if converted mesh) | `CAD` |

## 3. Global Mesh Properties

| Property | Measured Value | Source |
|---|---|---|
| Bounding box min (`X, Y, Z`) | `[-28.00, -40.00, 0.00] mm` | `STL` |
| Bounding box max (`X, Y, Z`) | `[35.50, 40.00, 16.75] mm` | `STL` |
| Extents (`ΔX × ΔY × ΔZ`) | **`63.50 × 80.00 × 16.75 mm`** | `STL` |
| Volume | **`32,387.6 mm³`** (`32.39 cm³`) | `STL` |
| Surface area | `15,292.7 mm²` | `STL` |
| Center of mass | `[-0.10, -0.15, 4.48] mm` | `STL` |
| Triangles / vertices | `20,378` tris / `10,149` verts | `STL` |
| Shells / Euler | `1` shell(s) / Euler `-40` | `STL` |
| Watertight / non-manifold edges | **`True`** / `0` non-manifold edges | `STL` |

## 4. Dimensioned Drawings & Isometric Views

![Dimensioned Top, Front, Side and Section A-A drawing of X_Carriage_v1.2](images/X_Carriage_v1.2_drawing.png)

![Solid shaded dual-angle isometric views of X_Carriage_v1.2](images/X_Carriage_v1.2_iso.png)

## 5. Measured Features (Every Detected Loop, Cradle, Wall & Chamfer)

### 5.1 Holes, Hex Nut Traps & Slots / Pockets (Dense Orthogonal Slicing)

| ID | Type | Axis | Center (mm) | Measured Size | Depth & Span (mm) | Thru/Blind | Likely Design Intent (Tag) | Source |
|---|---|---|---|---|---|---|---|---|
| `F1` | Slot / pocket / inner loop | `X` | Y=`-13.25`, Z=`7.43` | `5.60 × 2.85` mm | `0.73` (`-28.00..-27.27`) | Blind / internal | M3 self-tap / snug clearance (`EST`) | `STL` |
| `F2` | Slot / pocket / inner loop | `X` | Y=`-13.25`, Z=`7.45` | `5.60 × 2.90` mm | `0.75` (`-22.77..-22.02`) | Blind / internal | M3 self-tap / snug clearance (`EST`) | `STL` |
| `F3` | Slot / pocket / inner loop | `X` | Y=`-13.25`, Z=`7.80` | `5.60 × 3.60` mm | `0.75` (`-27.27..-26.52`) | Blind / internal | Verify mating feature (`UNKNOWN`) | `STL` |
| `F4` | Slot / pocket / inner loop | `X` | Y=`-13.25`, Z=`7.82` | `5.60 × 3.65` mm | `0.75` (`-23.52..-22.77`) | Blind / internal | Verify mating feature (`UNKNOWN`) | `STL` |
| `F5` | Slot / pocket / inner loop | `X` | Y=`-6.75`, Z=`12.27` | `6.50 × 2.54` mm | `3.75` (`13.76..17.51`) | Blind / internal | Verify mating feature (`UNKNOWN`) | `STL` |
| `F6` | Slot / pocket / inner loop | `X` | Y=`-6.75`, Z=`12.56` | `6.50 × 3.12` mm | `0.75` (`13.01..13.76`) | Blind / internal | M3 self-tap / snug clearance (`EST`) | `STL` |
| `F7` | Slot / pocket / inner loop | `X` | Y=`-6.75`, Z=`12.63` | `6.50 × 3.26` mm | `0.50` (`17.51..18.01`) | Blind / internal | M3 clearance (3.2–3.4 mm) (`STD`) | `STL` |
| `F8` | Slot / pocket / inner loop | `X` | Y=`0.00`, Z=`7.43` | `5.60 × 2.85` mm | `0.73` (`-28.00..-27.27`) | Blind / internal | M3 self-tap / snug clearance (`EST`) | `STL` |
| `F9` | Slot / pocket / inner loop | `X` | Y=`0.00`, Z=`7.45` | `5.60 × 2.90` mm | `0.75` (`-22.77..-22.02`) | Blind / internal | M3 self-tap / snug clearance (`EST`) | `STL` |
| `F10` | Slot / pocket / inner loop | `X` | Y=`0.00`, Z=`7.80` | `5.60 × 3.60` mm | `0.75` (`-27.27..-26.52`) | Blind / internal | Verify mating feature (`UNKNOWN`) | `STL` |
| `F11` | Slot / pocket / inner loop | `X` | Y=`0.00`, Z=`7.82` | `5.60 × 3.65` mm | `0.75` (`-23.52..-22.77`) | Blind / internal | Verify mating feature (`UNKNOWN`) | `STL` |
| `F12` | Slot / pocket / inner loop | `X` | Y=`6.75`, Z=`12.27` | `6.50 × 2.54` mm | `3.75` (`13.76..17.51`) | Blind / internal | Verify mating feature (`UNKNOWN`) | `STL` |
| `F13` | Slot / pocket / inner loop | `X` | Y=`6.75`, Z=`12.56` | `6.50 × 3.12` mm | `0.75` (`13.01..13.76`) | Blind / internal | M3 self-tap / snug clearance (`EST`) | `STL` |
| `F14` | Slot / pocket / inner loop | `X` | Y=`6.75`, Z=`12.63` | `6.50 × 3.26` mm | `0.50` (`17.51..18.01`) | Blind / internal | M3 clearance (3.2–3.4 mm) (`STD`) | `STL` |
| `F15` | Slot / pocket / inner loop | `X` | Y=`13.25`, Z=`7.43` | `5.60 × 2.85` mm | `0.73` (`-28.00..-27.27`) | Blind / internal | M3 self-tap / snug clearance (`EST`) | `STL` |
| `F16` | Slot / pocket / inner loop | `X` | Y=`13.25`, Z=`7.45` | `5.60 × 2.90` mm | `0.75` (`-22.77..-22.02`) | Blind / internal | M3 self-tap / snug clearance (`EST`) | `STL` |
| `F17` | Slot / pocket / inner loop | `X` | Y=`13.25`, Z=`7.80` | `5.60 × 3.60` mm | `0.75` (`-27.27..-26.52`) | Blind / internal | Verify mating feature (`UNKNOWN`) | `STL` |
| `F18` | Slot / pocket / inner loop | `X` | Y=`13.25`, Z=`7.82` | `5.60 × 3.65` mm | `0.75` (`-23.52..-22.77`) | Blind / internal | Verify mating feature (`UNKNOWN`) | `STL` |
| `F19` | Circular hole/bore | `Z` | X=`-25.00`, Y=`-13.25` | Ø`3.00` mm | `2.26` (`3.74..5.99`) | Blind / internal | M3 self-tap / snug clearance (`EST`) | `STL` |
| `F20` | Circular hole/bore | `Z` | X=`-25.00`, Y=`-0.00` | Ø`3.00` mm | `2.26` (`3.74..5.99`) | Blind / internal | M3 self-tap / snug clearance (`EST`) | `STL` |
| `F21` | Circular hole/bore | `Z` | X=`-25.00`, Y=`13.25` | Ø`3.00` mm | `2.26` (`3.74..5.99`) | Blind / internal | M3 self-tap / snug clearance (`EST`) | `STL` |
| `F22` | Circular hole/bore | `Z` | X=`-15.25`, Y=`-37.00` | Ø`3.30` mm | `12.29` (`0.48..12.76`) | Blind / internal | M3 clearance (3.2–3.4 mm) (`STD`) | `STL` |
| `F23` | Circular hole/bore | `Z` | X=`-15.25`, Y=`37.00` | Ø`3.30` mm | `12.29` (`0.48..12.76`) | Blind / internal | M3 clearance (3.2–3.4 mm) (`STD`) | `STL` |
| `F24` | Circular hole/bore | `Z` | X=`-8.50`, Y=`-9.50` | Ø`3.30` mm | `3.01` (`0.48..3.48`) | Blind / internal | M3 clearance (3.2–3.4 mm) (`STD`) | `STL` |
| `F25` | Circular hole/bore | `Z` | X=`-8.50`, Y=`-9.50` | Ø`6.50` mm | `2.51` (`3.49..5.99`) | Blind / internal | M3 SHCS head / M3 nut pocket / 6 mm boss (`EST`) | `STL` |
| `F26` | Circular hole/bore | `Z` | X=`-8.50`, Y=`9.50` | Ø`3.30` mm | `3.01` (`0.48..3.48`) | Blind / internal | M3 clearance (3.2–3.4 mm) (`STD`) | `STL` |
| `F27` | Circular hole/bore | `Z` | X=`-8.50`, Y=`9.50` | Ø`6.50` mm | `2.51` (`3.49..5.99`) | Blind / internal | M3 SHCS head / M3 nut pocket / 6 mm boss (`EST`) | `STL` |
| `F28` | Circular hole/bore | `Z` | X=`0.00`, Y=`-14.50` | Ø`6.50` mm | `2.01` (`0.48..2.48`) | Blind / internal | M3 SHCS head / M3 nut pocket / 6 mm boss (`EST`) | `STL` |
| `F29` | Circular hole/bore | `Z` | X=`-0.00`, Y=`-14.50` | Ø`3.30` mm | `8.78` (`3.99..12.76`) | Blind / internal | M3 clearance (3.2–3.4 mm) (`STD`) | `STL` |
| `F30` | Circular hole/bore | `Z` | X=`-0.00`, Y=`14.50` | Ø`6.50` mm | `2.01` (`0.48..2.48`) | Blind / internal | M3 SHCS head / M3 nut pocket / 6 mm boss (`EST`) | `STL` |
| `F31` | Circular hole/bore | `Z` | X=`0.00`, Y=`14.50` | Ø`3.30` mm | `8.78` (`3.99..12.76`) | Blind / internal | M3 clearance (3.2–3.4 mm) (`STD`) | `STL` |
| `F32` | Circular hole/bore | `Z` | X=`8.50`, Y=`-9.50` | Ø`3.30` mm | `3.01` (`0.48..3.48`) | Blind / internal | M3 clearance (3.2–3.4 mm) (`STD`) | `STL` |
| `F33` | Circular hole/bore | `Z` | X=`8.50`, Y=`-9.50` | Ø`6.50` mm | `2.51` (`3.49..5.99`) | Blind / internal | M3 SHCS head / M3 nut pocket / 6 mm boss (`EST`) | `STL` |
| `F34` | Circular hole/bore | `Z` | X=`8.50`, Y=`9.50` | Ø`3.30` mm | `3.01` (`0.48..3.48`) | Blind / internal | M3 clearance (3.2–3.4 mm) (`STD`) | `STL` |
| `F35` | Circular hole/bore | `Z` | X=`8.50`, Y=`9.50` | Ø`6.50` mm | `2.51` (`3.49..5.99`) | Blind / internal | M3 SHCS head / M3 nut pocket / 6 mm boss (`EST`) | `STL` |
| `F36` | Circular hole/bore | `Z` | X=`15.25`, Y=`-37.00` | Ø`3.30` mm | `12.29` (`0.48..12.76`) | Blind / internal | M3 clearance (3.2–3.4 mm) (`STD`) | `STL` |
| `F37` | Circular hole/bore | `Z` | X=`15.25`, Y=`37.00` | Ø`3.30` mm | `12.29` (`0.48..12.76`) | Blind / internal | M3 clearance (3.2–3.4 mm) (`STD`) | `STL` |
| `F38` | Circular hole/bore | `Z` | X=`24.75`, Y=`34.50` | Ø`3.00` mm | `5.52` (`0.48..5.99`) | Blind / internal | M3 self-tap / snug clearance (`EST`) | `STL` |
| `F39` | Circular hole/bore | `Z` | X=`32.00`, Y=`-17.75` | Ø`3.00` mm | `5.52` (`0.48..5.99`) | Blind / internal | M3 self-tap / snug clearance (`EST`) | `STL` |
| `F40` | Circular hole/bore | `Z` | X=`32.00`, Y=`1.25` | Ø`3.00` mm | `5.52` (`0.48..5.99`) | Blind / internal | M3 self-tap / snug clearance (`EST`) | `STL` |

### Concentric Stepped Feature Stacks

- Axis `Z` at X=`-8.50`, Y=`-9.50`: circle `3.30` (`0.48..3.48`, d=`3.01`) → circle `6.50` (`3.49..5.99`, d=`2.51`)
- Axis `Z` at X=`-8.50`, Y=`9.50`: circle `3.30` (`0.48..3.48`, d=`3.01`) → circle `6.50` (`3.49..5.99`, d=`2.51`)
- Axis `Z` at X=`0.00`, Y=`-14.50`: circle `6.50` (`0.48..2.48`, d=`2.01`) → circle `3.30` (`3.99..12.76`, d=`8.78`)
- Axis `Z` at X=`0.00`, Y=`14.50`: circle `6.50` (`0.48..2.48`, d=`2.01`) → circle `3.30` (`3.99..12.76`, d=`8.78`)
- Axis `Z` at X=`8.50`, Y=`-9.50`: circle `3.30` (`0.48..3.48`, d=`3.01`) → circle `6.50` (`3.49..5.99`, d=`2.51`)
- Axis `Z` at X=`8.50`, Y=`9.50`: circle `3.30` (`0.48..3.48`, d=`3.01`) → circle `6.50` (`3.49..5.99`, d=`2.51`)

### 5.2 Partial Cylindrical Cradles, Rod Seats & Large Fillets

| ID | Surface | Axis | Center (mm) | Measured Ø (R) | Axial Span (mm) | Coverage | Fit RMSE | Source |
|---|---|---|---|---|---|---|---|---|
| `C1` | Concave cradle/bore | `X` | Y=`25.75`, Z=`13.80` | Ø`15.50` (`R=7.75`) | `40.00` (`-20.00..20.00`) | `77.3°` | `0.000` | `STL` |
| `C2` | Concave cradle/bore | `X` | Y=`-25.75`, Z=`13.80` | Ø`15.50` (`R=7.75`) | `40.00` (`-20.00..20.00`) | `77.3°` | `0.000` | `STL` |
| `C3` | Concave cradle/bore | `X` | Y=`-25.75`, Z=`13.80` | Ø`15.50` (`R=7.75`) | `18.00` (`-9.00..9.00`) | `76.9°` | `0.000` | `STL` |
| `C4` | Concave cradle/bore | `X` | Y=`25.75`, Z=`13.80` | Ø`15.50` (`R=7.75`) | `18.00` (`-9.00..9.00`) | `76.9°` | `0.000` | `STL` |
| `C5` | Concave cradle/bore | `Z` | X=`-15.25`, Y=`37.00` | Ø`3.30` (`R=1.65`) | `12.25` (`0.50..12.75`) | `78.8°` | `0.000` | `STL` |
| `C6` | Concave cradle/bore | `Z` | X=`-15.25`, Y=`-37.00` | Ø`3.30` (`R=1.65`) | `12.25` (`0.50..12.75`) | `78.8°` | `0.000` | `STL` |
| `C7` | Concave cradle/bore | `Z` | X=`-15.25`, Y=`37.00` | Ø`3.30` (`R=1.65`) | `12.25` (`0.50..12.75`) | `78.8°` | `0.000` | `STL` |
| `C8` | Concave cradle/bore | `Z` | X=`15.25`, Y=`37.00` | Ø`3.30` (`R=1.65`) | `12.25` (`0.50..12.75`) | `78.8°` | `0.000` | `STL` |
| `C9` | Concave cradle/bore | `Z` | X=`15.25`, Y=`37.00` | Ø`3.30` (`R=1.65`) | `12.25` (`0.50..12.75`) | `78.8°` | `0.000` | `STL` |
| `C10` | Concave cradle/bore | `Z` | X=`15.25`, Y=`37.00` | Ø`3.30` (`R=1.65`) | `12.25` (`0.50..12.75`) | `78.8°` | `0.000` | `STL` |
| `C11` | Concave cradle/bore | `Z` | X=`15.25`, Y=`37.00` | Ø`3.30` (`R=1.65`) | `12.25` (`0.50..12.75`) | `78.8°` | `0.000` | `STL` |
| `C12` | Concave cradle/bore | `Z` | X=`-15.25`, Y=`-37.00` | Ø`3.30` (`R=1.65`) | `12.25` (`0.50..12.75`) | `78.8°` | `0.000` | `STL` |
| `C13` | Concave cradle/bore | `Z` | X=`-15.25`, Y=`-37.00` | Ø`3.30` (`R=1.65`) | `12.25` (`0.50..12.75`) | `78.8°` | `0.000` | `STL` |
| `C14` | Concave cradle/bore | `Z` | X=`15.25`, Y=`-37.00` | Ø`3.30` (`R=1.65`) | `12.25` (`0.50..12.75`) | `78.8°` | `0.000` | `STL` |
| `C15` | Concave cradle/bore | `Z` | X=`15.25`, Y=`-37.00` | Ø`3.30` (`R=1.65`) | `12.25` (`0.50..12.75`) | `78.8°` | `0.000` | `STL` |
| `C16` | Concave cradle/bore | `Z` | X=`15.25`, Y=`-37.00` | Ø`3.30` (`R=1.65`) | `12.25` (`0.50..12.75`) | `78.8°` | `0.000` | `STL` |
| `C17` | Concave cradle/bore | `Z` | X=`15.25`, Y=`-37.00` | Ø`3.30` (`R=1.65`) | `12.25` (`0.50..12.75`) | `78.8°` | `0.000` | `STL` |
| `C18` | Concave cradle/bore | `Z` | X=`-15.25`, Y=`37.00` | Ø`3.30` (`R=1.65`) | `12.25` (`0.50..12.75`) | `78.8°` | `0.000` | `STL` |

### 5.3 Major Axis-Aligned Planar Faces (Walls, Flanges & Steps)

| Facing | Plane Coordinate | Area | Bounding Span (mm) | Source |
|---|---|---|---|---|
| `+X` | `X = 28.00` mm | `270.1` mm² | `X[28.0..28.0] Y[-34.6..34.6] Z[0.5..6.0]` | `STL` |
| `+X` | `X = 18.00` mm | `266.5` mm² | `X[18.0..18.0] Y[-16.0..16.0] Z[6.0..15.8]` | `STL` |
| `+X` | `X = -22.00` mm | `90.2` mm² | `X[-22.0..-22.0] Y[-16.5..16.5] Z[8.5..13.8]` | `STL` |
| `-X` | `X = -28.00` mm | `616.1` mm² | `X[-28.0..-28.0] Y[-34.6..34.6] Z[0.5..13.8]` | `STL` |
| `-X` | `X = 13.00` mm | `198.2` mm² | `X[13.0..13.0] Y[-16.0..16.0] Z[6.0..15.8]` | `STL` |
| `-X` | `X = 11.25` mm | `88.2` mm² | `X[11.2..11.2] Y[-40.0..40.0] Z[0.5..12.8]` | `STL` |
| `+Y` | `Y = 40.00` mm | `196.0` mm² | `X[-19.2..19.2] Y[40.0..40.0] Z[0.5..12.8]` | `STL` |
| `+Y` | `Y = 37.50` mm | `188.6` mm² | `X[-25.1..25.1] Y[37.5..37.5] Z[0.5..6.0]` | `STL` |
| `+Y` | `Y = 35.50` mm | `162.0` mm² | `X[-20.0..20.0] Y[35.5..35.5] Z[6.0..12.8]` | `STL` |
| `-Y` | `Y = -40.00` mm | `196.0` mm² | `X[-19.2..19.2] Y[-40.0..-40.0] Z[0.5..12.8]` | `STL` |
| `-Y` | `Y = -37.50` mm | `188.6` mm² | `X[-25.1..25.1] Y[-37.5..-37.5] Z[0.5..6.0]` | `STL` |
| `-Y` | `Y = -35.50` mm | `162.0` mm² | `X[-20.0..20.0] Y[-35.5..-35.5] Z[6.0..12.8]` | `STL` |
| `+Z` | `Z = 6.00` mm | `2310.4` mm² | `X[-28.0..35.5] Y[-37.5..37.5] Z[6.0..6.1]` | `STL` |
| `+Z` | `Z = 12.75` mm | `405.0` mm² | `X[-20.0..20.0] Y[-40.0..40.0] Z[12.8..12.8]` | `STL` |
| `+Z` | `Z = 3.50` mm | `98.5` mm² | `X[-11.8..11.8] Y[-12.8..12.8] Z[3.5..3.5]` | `STL` |
| `-Z` | `Z = -0.00` mm | `3974.7` mm² | `X[-27.5..35.0] Y[-39.5..39.5] Z[0.0..0.0]` | `STL` |
| `-Z` | `Z = 13.50` mm | `39.0` mm² | `X[14.0..17.0] Y[-10.0..10.0] Z[13.5..13.5]` | `STL` |

### 5.4 Major Angled Planar Faces (Chamfers, Gussets & Ramps)

| Center (X, Y, Z mm) | Unit Normal | Angle from Z | Area | Source |
|---|---|---|---|---|
| `-19.32, 0.00, 9.25` | `[0.814, 0.0, 0.581]` | `54.5°` | `177.9` mm² | `STL` |
| `10.50, 0.00, 10.88` | `[-0.89, 0.0, 0.456]` | `62.9°` | `76.7` mm² | `STL` |
| `-23.72, 18.77, 9.45` | `[-0.0, 0.84, 0.542]` | `57.2°` | `76.2` mm² | `STL` |
| `-23.72, -18.77, 9.45` | `[-0.0, -0.84, 0.542]` | `57.2°` | `76.2` mm² | `STL` |
| `-27.75, 0.00, 0.25` | `[-0.707, 0.0, -0.707]` | `45.0°` | `48.8` mm² | `STL` |
| `13.50, 0.00, 16.25` | `[-0.707, 0.0, 0.707]` | `45.0°` | `45.3` mm² | `STL` |
| `17.50, 0.00, 16.25` | `[0.707, 0.0, 0.707]` | `45.0°` | `45.3` mm² | `STL` |
| `27.75, 1.92, 0.25` | `[0.707, 0.0, -0.707]` | `45.0°` | `39.6` mm² | `STL` |

## 6. Reference Photos

- [`references/photos/my_printer/WhatsApp Image 2026-12-29 at 9.29.24 PM.jpeg`](../../references/photos/my_printer/WhatsApp%20Image%202026-12-29%20at%209.29.24%20PM.jpeg)
- [`references/photos/tech2c_original/X_carriage.jpg`](../../references/photos/tech2c_original/X_carriage.jpg)
- [`references/photos/tech2c_original/X_carriage_front.jpg`](../../references/photos/tech2c_original/X_carriage_front.jpg)
- [`references/photos/tech2c_original/X_carriage_side.jpg`](../../references/photos/tech2c_original/X_carriage_side.jpg)
- [`references/photos/tech2c_original/X_carriage_top.jpg`](../../references/photos/tech2c_original/X_carriage_top.jpg)

## 7. Suggested SolidCraft Modelling Order & Editable Parameters

### Modelling Order
1. Base plate sketch on `XY` (`Z = 0..6.0 mm`), rounded corners + `+X` 3-tab X-endstop ear profile (`X = -28.0..+35.5`, `Y = -40.0..+40.0`).
2. Two X-bearing cradle blocks centered at `Y = ±25.75 mm` (`Z = 0..12.75 mm`) cut with `Ø15.50 mm` semicylindrical seats along `X` (`40 mm` wide).
3. Belt-clamp tower on `−X` (`X = -28.0..-22.0`, `Z = 6.0..13.75`) with rear gusset chamfer down to `Z = 6.0`, plus `3×` horizontal/vertical `Ø3.0 mm` holes at `Y = -13.25 / 0 / +13.25`.
4. Belt-loop vertical bridge on `+X` (`X = +13.0..+18.0`, `Y = -16.0..+16.0`, `Z = 6.0..16.75`) with horizontal zip-tie/belt slots.
5. Cut `4×` E3D mount holes (`X = ±8.5, Y = ±9.5`, `Ø3.3` thru + `Ø6.5` hex/nut pocket), `2×` optional center holes (`X = 0, Y = ±14.5`), `4×` clamp holes (`X = ±15.25, Y = ±37.0`, `Ø3.3`), and `3×` endstop PCB tabs (`Ø3.0`).
6. Add base chamfer (`0.5 mm` on `Z = 0`) and fillets matching STL.

### Recommended Editable Parameters (for Parametric Rebuild / Web Configurator)
- `x_rod_pitch` (`51.50 mm`) — vertical spacing between upper/lower X bearing cradles
- `bearing_od_d` (`15.50 mm`) — X bearing seat diameter (`LM8UU`/bushing OD + clearance)
- `toolhead_pitch_x/y` (`17.0 × 19.0 mm`) — swappable hotend mount bolt pattern (e.g. Prusa Nextruder adapter)
- `belt_clamp_pitch` (`13.25 mm`) — `X_Carriage_beltclamp` screw pitch
- `base_t` (`6.00 mm`) — plate thickness (stiffness vs mass)
- `rod_clamp_pitch_x` (`30.50 mm`) — clamp bolt spacing across `X = ±15.25`

## 8. Critical Fits, Print Orientation & Open Questions

- **Critical fits:** Bearing cradle `Ø15.50 mm` holds `Ø15.0 mm` OD `LM8UU` / `Dual_bushing_holder` (`+0.50 mm` clearance/crush); E3D 4-bolt pattern `17.0 × 19.0 mm` is the critical swappable toolhead interface; `Belt_Lower_BLACK_Body` intentionally engages the belt slot (`4.34 mm³` grip in assembly).
- **Print orientation:** Flat back face `Z = 0` on build plate (matches STL orientation); no supports required; 3–4 perimeters, 40–50% infill.
- **Open questions:**
- Verify exact X-bearing type installed on the physical printer (`4× LM8UU` vs `2× Dual_bushing_holder`).
- Confirm whether the 3 `+X` X-endstop PCB tabs should be optional/suppressed in the parametric web-configurator model (user uses clip-on `EndStopNano_8mm`).
- Standardize `toolhead_pitch_x/y` if adopting a multi-toolhead mount plate (e.g., Prusa / Dragon / Stealthburner).

## 9. Acceptance Checks (Target Rebuild vs. Source STL)

| Check | Target Value | Allowed Tolerance |
|---|---|---|
| Bounding box (`ΔX × ΔY × ΔZ`) | `63.50 × 80.00 × 16.75 mm` | `±0.05 mm` per axis |
| Volume | `32,387.6 mm³` | `±1.0%` (`32,063.7..32,711.5 mm³`) |
| Primary holes / bores | `Z` (-25.00, -13.25) Ø3.00, `Z` (-25.00, -0.00) Ø3.00, `Z` (-25.00, 13.25) Ø3.00, `Z` (-15.25, -37.00) Ø3.30, `Z` (-15.25, 37.00) Ø3.30, `Z` (-8.50, -9.50) Ø3.30 | Center `±0.05 mm`, Ø `±0.05 mm` |
| Max surface deviation vs. STL | `original/tech2c/stl/X_Carriage_v1.2.stl` | **`≤ 0.10 mm`** (95th pct `≤ 0.05 mm`; excl. intentional bug-fixes like non-manifold repair) |
| Watertightness | Single closed solid | `closed = true`, `0` non-manifold edges |

*Self-test note:* Primary envelope, plane heights, bore diameters, centers, and cross-section profile are fully specified across Sections 3–5 and both embedded images. Minor decorative corner radii `< 1.5 mm` not flagged in §5.2 should be matched visually against the Top/Front/Side drawings (`images/X_Carriage_v1.2_drawing.png`) and verified by the `≤ 0.10 mm` surface-deviation check.
