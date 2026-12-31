# HE-001 — `E3D_mount_v1.1` Design Spec

> **Status / Qty:** `1 (active)` | **Source STL:** `original/tech2c/stl/E3D_mount_v1.1.stl` | **Existing `.sc` counterpart:** `cad/as_built/printed_parts/E3D_mount_v1.1.sc` | **Tag baseline:** `STL` (measured by `Vernier` via `trimesh`)

---

## 1. Purpose, Location & Mating Hardware

- **Purpose:** Holds the E3D V6 Bowden hotend groove collar (`Ø16.2 / Ø12.2 mm`), receives `E3D_clamp` (`26.0 mm` pitch), mounts the `5015` radial part-cooling blower (`Ø4.5 mm` M4 arm), and carries unused optional inductive probe mount tabs (`HE-003`).
- **Location in printer:** Bolted to front (`-Y` in assembly) of `X_Carriage_v1.2` via 4× M3×12 screws on `17.0 × 19.0 mm` pattern.
- **Mating parts & hardware:**
- `X_Carriage_v1.2` (`4× M3`, `X=±8.5, Y=±9.5` in STL local XY)
- `E3D_clamp` (`2× M3×16` at `26.0 mm` pitch, `Z ≈ 27.25 mm`)
- `E3D V6` hotend (`Ø16.0 / Ø12.0` groove mount)
- `5015` blower fan (`1× M4` at `Ø4.5 mm`, `Y ≈ +49 mm` arm)
- Optional `HE-003` sensor mount (`2× Ø2.9 mm` tabs)
- **Inferred / unconfirmed details:** Confirmed installed in white on user's printer (`9.29.24 PM.jpeg`); `HE-003` probe mount and `HE-004` fan duct are NOT installed.

## 2. Source Metadata & Coordinate Frame

| Field | Value | Source |
|---|---|---|
| Source file | `original/tech2c/stl/E3D_mount_v1.1.stl` | `STL` |
| SHA-256 | `4da467d12c00e2f7173fc02511eea13803130f7c1f1c5c6d5e68065dbe1a027f` | `STL` |
| Licence | unknown — verify upstream Tech2C (Thingiverse 1752766) | `DIM` |
| Units | `mm` (verified vs. standard fasteners / rods / 2020) | `STD`/`STL` |
| Origin | `[0, 0, 0]` = native STL coordinate origin (bbox min `[-22.50, -30.50, 0.00]` mm) | `STL` |
| Axes | Right-handed (`+X`, `+Y`, `+Z` as stored in STL; print bed rests at `Z = 0.00 mm`) | `STL` |
| Converted-mesh `.sc` | `cad/as_built/printed_parts/E3D_mount_v1.1.sc` (`0` user parameters if converted mesh) | `CAD` |

## 3. Global Mesh Properties

| Property | Measured Value | Source |
|---|---|---|
| Bounding box min (`X, Y, Z`) | `[-22.50, -30.50, 0.00] mm` | `STL` |
| Bounding box max (`X, Y, Z`) | `[22.50, 54.00, 32.50] mm` | `STL` |
| Extents (`ΔX × ΔY × ΔZ`) | **`45.00 × 84.50 × 32.50 mm`** | `STL` |
| Volume | **`22,731.8 mm³`** (`22.73 cm³`) | `STL` |
| Surface area | `10,387.5 mm²` | `STL` |
| Center of mass | `[-0.25, 2.58, 8.75] mm` | `STL` |
| Triangles / vertices | `14,728` tris / `7,340` verts | `STL` |
| Shells / Euler | `1` shell(s) / Euler `-24` | `STL` |
| Watertight / non-manifold edges | **`True`** / `0` non-manifold edges | `STL` |

## 4. Dimensioned Drawings & Isometric Views

![Dimensioned Top, Front, Side and Section A-A drawing of E3D_mount_v1.1](images/E3D_mount_v1.1_drawing.png)

![Solid shaded dual-angle isometric views of E3D_mount_v1.1](images/E3D_mount_v1.1_iso.png)

## 5. Measured Features (Every Detected Loop, Cradle, Wall & Chamfer)

### 5.1 Holes, Hex Nut Traps & Slots / Pockets (Dense Orthogonal Slicing)

| ID | Type | Axis | Center (mm) | Measured Size | Depth & Span (mm) | Thru/Blind | Likely Design Intent (Tag) | Source |
|---|---|---|---|---|---|---|---|---|
| `F1` | Circular hole/bore | `X` | Y=`-25.38`, Z=`3.75` | Ø`3.30` mm | `1.00` (`16.52..17.52`) | Blind / internal | M3 clearance (3.2–3.4 mm) (`STD`) | `STL` |
| `F2` | Circular hole/bore | `X` | Y=`-18.02`, Z=`3.75` | Ø`3.30` mm | `1.00` (`16.52..17.52`) | Blind / internal | M3 clearance (3.2–3.4 mm) (`STD`) | `STL` |
| `F3` | Slot / pocket / inner loop | `Y` | X=`-13.05`, Z=`26.04` | `6.00 × 3.07` mm | `3.50` (`2.49..6.00`) | Blind / internal | M3 self-tap / snug clearance (`EST`) | `STL` |
| `F4` | Slot / pocket / inner loop | `Y` | X=`-13.05`, Z=`26.54` | `6.00 × 4.07` mm | `0.75` (`1.74..2.49`) | Blind / internal | M4 clearance (4.3–4.5 mm) (`STD`) | `STL` |
| `F5` | Slot / pocket / inner loop | `Y` | X=`0.00`, Z=`14.60` | `19.50 × 15.20` mm | `12.01` (`-6.01..6.00`) | Blind / internal | LM8UU / LM8LUU (Ø15 mm OD) seat (`STD`) | `STL` |
| `F6` | Slot / pocket / inner loop | `Y` | X=`13.05`, Z=`26.04` | `6.00 × 3.07` mm | `3.50` (`2.49..6.00`) | Blind / internal | M3 self-tap / snug clearance (`EST`) | `STL` |
| `F7` | Slot / pocket / inner loop | `Y` | X=`13.05`, Z=`26.54` | `6.00 × 4.07` mm | `0.75` (`1.74..2.49`) | Blind / internal | M4 clearance (4.3–4.5 mm) (`STD`) | `STL` |
| `F8` | Circular hole/bore | `Z` | X=`-13.50`, Y=`-18.50` | Ø`2.90` mm | `6.51` (`0.48..6.99`) | Blind / internal | M3 self-tap / snug clearance (`EST`) | `STL` |
| `F9` | Circular hole/bore | `Z` | X=`-13.00`, Y=`0.00` | Ø`3.30` mm | `6.01` (`18.50..24.51`) | Blind / internal | M3 clearance (3.2–3.4 mm) (`STD`) | `STL` |
| `F10` | Circular hole/bore | `Z` | X=`-8.50`, Y=`-9.50` | Ø`3.30` mm | `2.50` (`0.48..2.98`) | Blind / internal | M3 clearance (3.2–3.4 mm) (`STD`) | `STL` |
| `F11` | Slot / pocket / inner loop | `Z` | X=`-8.50`, Y=`-9.50` | `6.47 × 5.60` mm | `0.75` (`2.98..3.73`) | Blind / internal | M5 clearance (5.3–5.5 mm) (`STD`) | `STL` |
| `F12` | Hex nut trap / pocket | `Z` | X=`-8.50`, Y=`-9.50` | `5.60` AF (Ø`6.47` circum.) | `2.50` (`3.73..6.23`) | Blind / internal | M3 hex nut trap (5.5 mm AF + clearance) (`STD`) | `STL` |
| `F13` | Slot / pocket / inner loop | `Z` | X=`-8.50`, Y=`-9.50` | `6.47 × 5.60` mm | `0.75` (`6.23..6.99`) | Blind / internal | M5 clearance (5.3–5.5 mm) (`STD`) | `STL` |
| `F14` | Circular hole/bore | `Z` | X=`-8.50`, Y=`9.50` | Ø`3.30` mm | `2.50` (`0.48..2.98`) | Blind / internal | M3 clearance (3.2–3.4 mm) (`STD`) | `STL` |
| `F15` | Slot / pocket / inner loop | `Z` | X=`-8.50`, Y=`9.50` | `6.47 × 5.60` mm | `0.75` (`2.98..3.73`) | Blind / internal | M5 clearance (5.3–5.5 mm) (`STD`) | `STL` |
| `F16` | Hex nut trap / pocket | `Z` | X=`-8.50`, Y=`9.50` | `5.60` AF (Ø`6.47` circum.) | `2.50` (`3.73..6.23`) | Blind / internal | M3 hex nut trap (5.5 mm AF + clearance) (`STD`) | `STL` |
| `F17` | Slot / pocket / inner loop | `Z` | X=`-8.50`, Y=`9.50` | `6.47 × 5.60` mm | `0.75` (`6.23..6.99`) | Blind / internal | M5 clearance (5.3–5.5 mm) (`STD`) | `STL` |
| `F18` | Slot / pocket / inner loop | `Z` | X=`-7.50`, Y=`44.50` | `2.01 × 3.01` mm | `6.76` (`0.23..6.99`) | Blind / internal | Verify mating feature (`UNKNOWN`) | `STL` |
| `F19` | Circular hole/bore | `Z` | X=`-5.75`, Y=`49.50` | Ø`4.50` mm | `6.51` (`0.48..6.99`) | Blind / internal | M4 clearance (4.3–4.5 mm) (`STD`) | `STL` |
| `F20` | Circular hole/bore | `Z` | X=`8.50`, Y=`-9.50` | Ø`3.30` mm | `2.50` (`0.48..2.98`) | Blind / internal | M3 clearance (3.2–3.4 mm) (`STD`) | `STL` |
| `F21` | Slot / pocket / inner loop | `Z` | X=`8.50`, Y=`-9.50` | `6.47 × 5.60` mm | `0.75` (`2.98..3.73`) | Blind / internal | M5 clearance (5.3–5.5 mm) (`STD`) | `STL` |
| `F22` | Hex nut trap / pocket | `Z` | X=`8.50`, Y=`-9.50` | `5.60` AF (Ø`6.47` circum.) | `2.50` (`3.73..6.23`) | Blind / internal | M3 hex nut trap (5.5 mm AF + clearance) (`STD`) | `STL` |
| `F23` | Slot / pocket / inner loop | `Z` | X=`8.50`, Y=`-9.50` | `6.47 × 5.60` mm | `0.75` (`6.23..6.99`) | Blind / internal | M5 clearance (5.3–5.5 mm) (`STD`) | `STL` |
| `F24` | Circular hole/bore | `Z` | X=`8.50`, Y=`9.50` | Ø`3.30` mm | `2.50` (`0.48..2.98`) | Blind / internal | M3 clearance (3.2–3.4 mm) (`STD`) | `STL` |
| `F25` | Slot / pocket / inner loop | `Z` | X=`8.50`, Y=`9.50` | `6.47 × 5.60` mm | `0.75` (`2.98..3.73`) | Blind / internal | M5 clearance (5.3–5.5 mm) (`STD`) | `STL` |
| `F26` | Hex nut trap / pocket | `Z` | X=`8.50`, Y=`9.50` | `5.60` AF (Ø`6.47` circum.) | `2.50` (`3.73..6.23`) | Blind / internal | M3 hex nut trap (5.5 mm AF + clearance) (`STD`) | `STL` |
| `F27` | Slot / pocket / inner loop | `Z` | X=`8.50`, Y=`9.50` | `6.47 × 5.60` mm | `0.75` (`6.23..6.99`) | Blind / internal | M5 clearance (5.3–5.5 mm) (`STD`) | `STL` |
| `F28` | Circular hole/bore | `Z` | X=`13.00`, Y=`-0.00` | Ø`3.30` mm | `6.01` (`18.50..24.51`) | Blind / internal | M3 clearance (3.2–3.4 mm) (`STD`) | `STL` |
| `F29` | Circular hole/bore | `Z` | X=`13.50`, Y=`-18.50` | Ø`2.90` mm | `6.51` (`0.48..6.99`) | Blind / internal | M3 self-tap / snug clearance (`EST`) | `STL` |
| `F30` | Slot / pocket / inner loop | `Z` | X=`18.80`, Y=`-25.38` | `2.60 × 5.75` mm | `1.50` (`5.48..6.99`) | Blind / internal | Verify mating feature (`UNKNOWN`) | `STL` |
| `F31` | Slot / pocket / inner loop | `Z` | X=`18.80`, Y=`-18.02` | `2.60 × 5.75` mm | `1.50` (`5.48..6.99`) | Blind / internal | Verify mating feature (`UNKNOWN`) | `STL` |

### Concentric Stepped Feature Stacks

- Axis `Z` at X=`-8.50`, Y=`-9.50`: circle `3.30` (`0.48..2.98`, d=`2.50`) → hex `5.60` (`3.73..6.23`, d=`2.50`)
- Axis `Z` at X=`-8.50`, Y=`9.50`: circle `3.30` (`0.48..2.98`, d=`2.50`) → hex `5.60` (`3.73..6.23`, d=`2.50`)
- Axis `Z` at X=`8.50`, Y=`-9.50`: circle `3.30` (`0.48..2.98`, d=`2.50`) → hex `5.60` (`3.73..6.23`, d=`2.50`)
- Axis `Z` at X=`8.50`, Y=`9.50`: circle `3.30` (`0.48..2.98`, d=`2.50`) → hex `5.60` (`3.73..6.23`, d=`2.50`)

### 5.2 Partial Cylindrical Cradles, Rod Seats & Large Fillets

| ID | Surface | Axis | Center (mm) | Measured Ø (R) | Axial Span (mm) | Coverage | Fit RMSE | Source |
|---|---|---|---|---|---|---|---|---|
| `C1` | Concave cradle/bore | `Y` | X=`-0.00`, Z=`33.00` | Ø`16.20` (`R=8.10`) | `4.00` (`2.00..6.00`) | `79.7°` | `0.000` | `STL` |
| `C2` | Concave cradle/bore | `Y` | X=`0.00`, Z=`33.00` | Ø`16.20` (`R=8.10`) | `4.00` (`2.00..6.00`) | `79.7°` | `0.000` | `STL` |
| `C3` | Concave cradle/bore | `Y` | X=`0.00`, Z=`33.00` | Ø`12.20` (`R=6.10`) | `5.00` (`-3.00..2.00`) | `80.0°` | `0.000` | `STL` |
| `C4` | Concave cradle/bore | `Y` | X=`-0.00`, Z=`33.00` | Ø`12.20` (`R=6.10`) | `5.00` (`-3.00..2.00`) | `80.0°` | `0.000` | `STL` |
| `C5` | Concave cradle/bore | `Y` | X=`-0.00`, Z=`33.00` | Ø`16.20` (`R=8.10`) | `3.00` (`-6.00..-3.00`) | `79.7°` | `0.000` | `STL` |
| `C6` | Concave cradle/bore | `Y` | X=`0.00`, Z=`33.00` | Ø`16.20` (`R=8.10`) | `3.00` (`-6.00..-3.00`) | `79.7°` | `0.000` | `STL` |

### 5.3 Major Axis-Aligned Planar Faces (Walls, Flanges & Steps)

| Facing | Plane Coordinate | Area | Bounding Span (mm) | Source |
|---|---|---|---|---|
| `+X` | `X = 22.50` mm | `295.9` mm² | `X[22.5..22.5] Y[-29.6..18.6] Z[0.5..7.0]` | `STL` |
| `+X` | `X = -9.75` mm | `182.4` mm² | `X[-9.8..-9.8] Y[-6.0..6.0] Z[7.0..22.2]` | `STL` |
| `+X` | `X = -1.25` mm | `176.2` mm² | `X[-1.2..-1.2] Y[22.5..49.6] Z[0.5..7.0]` | `STL` |
| `-X` | `X = -22.50` mm | `241.8` mm² | `X[-22.5..-22.5] Y[-18.6..18.6] Z[0.5..7.0]` | `STL` |
| `-X` | `X = 9.75` mm | `182.4` mm² | `X[9.8..9.8] Y[-6.0..6.0] Z[7.0..22.2]` | `STL` |
| `-X` | `X = -10.25` mm | `176.2` mm² | `X[-10.2..-10.2] Y[22.5..49.6] Z[0.5..7.0]` | `STL` |
| `+Y` | `Y = 6.00` mm | `489.0` mm² | `X[-20.1..20.1] Y[6.0..6.0] Z[7.0..32.5]` | `STL` |
| `+Y` | `Y = 22.50` mm | `183.3` mm² | `X[-18.6..18.6] Y[22.5..22.5] Z[0.5..7.0]` | `STL` |
| `+Y` | `Y = 2.00` mm | `42.6` mm² | `X[-8.1..8.1] Y[2.0..2.0] Z[24.9..32.5]` | `STL` |
| `-Y` | `Y = -6.00` mm | `525.0` mm² | `X[-20.1..20.1] Y[-6.0..-6.0] Z[7.0..32.5]` | `STL` |
| `-Y` | `Y = -22.50` mm | `221.7` mm² | `X[-18.6..20.1] Y[-22.5..-22.5] Z[0.5..7.0]` | `STL` |
| `-Y` | `Y = -3.00` mm | `42.6` mm² | `X[-8.1..8.1] Y[-3.0..-3.0] Z[24.9..32.5]` | `STL` |
| `+Z` | `Z = 7.00` mm | `1879.1` mm² | `X[-22.5..22.5] Y[-30.5..54.0] Z[7.0..7.0]` | `STL` |
| `+Z` | `Z = 32.50` mm | `259.5` mm² | `X[-19.0..19.0] Y[-6.0..6.0] Z[32.5..32.5]` | `STL` |
| `+Z` | `Z = 24.50` mm | `86.1` mm² | `X[-16.1..16.1] Y[-3.5..6.0] Z[24.5..24.5]` | `STL` |
| `-Z` | `Z = -0.00` mm | `2111.9` mm² | `X[-22.0..22.0] Y[-30.0..53.5] Z[0.0..0.0]` | `STL` |
| `-Z` | `Z = 22.20` mm | `234.0` mm² | `X[-9.8..9.8] Y[-6.0..6.0] Z[22.2..22.2]` | `STL` |
| `-Z` | `Z = 27.50` mm | `35.8` mm² | `X[-16.1..16.1] Y[-3.5..6.0] Z[27.5..27.5]` | `STL` |

### 5.4 Major Angled Planar Faces (Chamfers, Gussets & Ramps)

| Center (X, Y, Z mm) | Unit Normal | Angle from Z | Area | Source |
|---|---|---|---|---|
| `20.75, 0.00, 17.00` | `[0.985, 0.0, 0.172]` | `80.1°` | `142.1` mm² | `STL` |
| `-20.75, 0.00, 17.00` | `[-0.985, 0.0, 0.172]` | `80.1°` | `142.1` mm² | `STL` |
| `22.25, -5.50, 0.25` | `[0.707, 0.0, -0.707]` | `45.0°` | `33.9` mm² | `STL` |
| `-22.25, 0.00, 0.25` | `[-0.707, 0.0, -0.707]` | `45.0°` | `26.2` mm² | `STL` |
| `-2.50, -22.25, 0.25` | `[0.0, -0.707, -0.707]` | `45.0°` | `22.6` mm² | `STL` |
| `1.71, 22.25, 0.25` | `[0.0, 0.707, -0.707]` | `45.0°` | `20.2` mm² | `STL` |
| `-1.50, 35.87, 0.25` | `[0.707, 0.0, -0.707]` | `45.0°` | `19.3` mm² | `STL` |
| `-10.00, 35.87, 0.25` | `[-0.707, 0.0, -0.707]` | `45.0°` | `19.3` mm² | `STL` |

## 6. Reference Photos

- [`references/photos/my_printer/WhatsApp Image 2026-12-29 at 9.29.24 PM.jpeg`](../../references/photos/my_printer/WhatsApp%20Image%202026-12-29%20at%209.29.24%20PM.jpeg)
- [`references/photos/tech2c_original/X_carriage_front.jpg`](../../references/photos/tech2c_original/X_carriage_front.jpg)
- [`references/photos/tech2c_original/X_carriage_side.jpg`](../../references/photos/tech2c_original/X_carriage_side.jpg)

## 7. Suggested SolidCraft Modelling Order & Editable Parameters

### Modelling Order
1. Base plate (`45.0 × ~50.0 × 7.0 mm` on `XY`) with extended `+Y` blower arm up to `Y = +53 mm` (`84.50 mm` total Y span).
2. Vertical E3D groove-mount block (`X = -22.5..+22.5`, rising to `Z = 32.50 mm`) with stepped semicylindrical cradle (`Ø16.20 mm` collar / `Ø12.20 mm` neck along `Y`).
3. Cut `4×` `Ø3.3 mm` carriage bolts + counterbores/nut traps (`17.0 × 19.0 mm`), `2×` `Ø3.3 mm` clamp bores + hex nut traps (`26.0 mm` pitch) into groove tower, `Ø4.5 mm` blower mount hole + slot on arm, and `2× Ø2.9 mm` lower tabs.

### Recommended Editable Parameters (for Parametric Rebuild / Web Configurator)
- `groove_outer_d` (`16.20 mm`) & `groove_neck_d` (`12.20 mm`) — E3D V6 collar interface
- `clamp_pitch` (`26.00 mm`) — `E3D_clamp` screw spacing
- `mount_pitch_x/y` (`17.0 × 19.0 mm`) — matches `X_Carriage_v1.2`
- `fan_arm_len` (`~53 mm` to `Y` tip) & `fan_hole_d` (`4.50 mm` M4) — 5015 blower position
- `base_t` (`7.00 mm`) — base plate thickness

## 8. Critical Fits, Print Orientation & Open Questions

- **Critical fits:** E3D groove mount is tight axial retention (`16.20 / 12.20 mm` vs standard `16.0 / 12.0 mm` V6 groove — verify `1.00 mm` clamp gap seen in `HyperCube_AsBuilt.sc`).
- **Print orientation:** Back mounting face `Z = 0` flat on build plate; no supports needed for the upward groove cradle.
- **Open questions:**
- Verify heatsink fan size (`3010` vs `4020`) and exact clearance to `5015` blower arm.
- Confirm whether to split out the probe mount interface cleanly for a future low-cost DIY BLTouch-style probe retrofit.

## 9. Acceptance Checks (Target Rebuild vs. Source STL)

| Check | Target Value | Allowed Tolerance |
|---|---|---|
| Bounding box (`ΔX × ΔY × ΔZ`) | `45.00 × 84.50 × 32.50 mm` | `±0.05 mm` per axis |
| Volume | `22,731.8 mm³` | `±1.0%` (`22,504.5..22,959.1 mm³`) |
| Primary holes / bores | `X` (-25.38, 3.75) Ø3.30, `X` (-18.02, 3.75) Ø3.30, `Z` (-13.50, -18.50) Ø2.90, `Z` (-13.00, 0.00) Ø3.30, `Z` (-8.50, -9.50) Ø3.30, `Z` (-8.50, 9.50) Ø3.30 | Center `±0.05 mm`, Ø `±0.05 mm` |
| Max surface deviation vs. STL | `original/tech2c/stl/E3D_mount_v1.1.stl` | **`≤ 0.10 mm`** (95th pct `≤ 0.05 mm`; excl. intentional bug-fixes like non-manifold repair) |
| Watertightness | Single closed solid | `closed = true`, `0` non-manifold edges |

*Self-test note:* Primary envelope, plane heights, bore diameters, centers, and cross-section profile are fully specified across Sections 3–5 and both embedded images. Minor decorative corner radii `< 1.5 mm` not flagged in §5.2 should be matched visually against the Top/Front/Side drawings (`images/E3D_mount_v1.1_drawing.png`) and verified by the `≤ 0.10 mm` surface-deviation check.
