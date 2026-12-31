# XY-004-8MM — `XY_Joiner_8mm_v1.1` Design Spec

> **Status / Qty:** `2 (active — right rotated 180° around Y)` | **Source STL:** `original/community/XY_Joiner_8mm_v1.1.stl` | **Existing `.sc` counterpart:** `cad/as_built/printed_parts/XY_Joiner_8mm_v1.1.sc` | **Tag baseline:** `STL` (measured by `Vernier` via `trimesh`)

---

## 1. Purpose, Location & Mating Hardware

- **Purpose:** Connects the two `8 mm` X smooth rods (`51.50 mm` vertical pitch) to each `LM8LUU` Y-axis linear bearing (`XY_Clamp_v1.1`), and carries `4× F623ZZ` flanged idler bearings (2 stacked pairs, `13.00 mm` vertical belt-plane offset) for the CoreXY belt deflection.
- **Location in printer:** Left & right ends of the moving X gantry, riding on the `8 mm` Y smooth rods via `LM8LUU` bearings.
- **Mating parts & hardware:**
- `2× X rods` (`Ø8 mm`, blind sockets `~19 mm` deep at `Z_pitch = 51.50 mm`? Note check axis in drawing!)
- `XY_Clamp_v1.1` (`4× M3`, `Ø3.3 mm`)
- `HW-LM8LUU` (`8×15×45 mm` in `Ø15.45 mm` cradle)
- `4× F623ZZ` flanged idlers on `2× Ø3.5 mm` axles
- **Inferred / unconfirmed details:** Confirmed as-built 8 mm X-rod variant supplied by user; right joiner flipped 180° around Y to match `9.29.15 PM.jpeg`. Legacy STL flange-lip graze (`0.707 mm³`) vs `F623ZZ` noted in `README_APPROX_AND_OPEN.md`.

## 2. Source Metadata & Coordinate Frame

| Field | Value | Source |
|---|---|---|
| Source file | `original/community/XY_Joiner_8mm_v1.1.stl` | `STL` |
| SHA-256 | `d70ae5997ef9c72a6c031a50d52a2e5d489845f98f82a7aae421da8f9428924b` | `STL` |
| Licence | unknown — verify upstream source | `DIM` |
| Units | `mm` (verified vs. standard fasteners / rods / 2020) | `STD`/`STL` |
| Origin | `[0, 0, 0]` = native STL coordinate origin (bbox min `[-20.00, -34.00, -2.25]` mm) | `STL` |
| Axes | Right-handed (`+X`, `+Y`, `+Z` as stored in STL; print bed rests at `Z = -2.25 mm`) | `STL` |
| Converted-mesh `.sc` | `cad/as_built/printed_parts/XY_Joiner_8mm_v1.1.sc` (`0` user parameters if converted mesh) | `CAD` |

## 3. Global Mesh Properties

| Property | Measured Value | Source |
|---|---|---|
| Bounding box min (`X, Y, Z`) | `[-20.00, -34.00, -2.25] mm` | `STL` |
| Bounding box max (`X, Y, Z`) | `[20.00, 34.00, 36.75] mm` | `STL` |
| Extents (`ΔX × ΔY × ΔZ`) | **`40.00 × 68.00 × 39.00 mm`** | `STL` |
| Volume | **`23,686.4 mm³`** (`23.69 cm³`) | `STL` |
| Surface area | `13,175.6 mm²` | `STL` |
| Center of mass | `[0.20, -0.18, 11.83] mm` | `STL` |
| Triangles / vertices | `13,000` tris / `6,474` verts | `STL` |
| Shells / Euler | `1` shell(s) / Euler `-26` | `STL` |
| Watertight / non-manifold edges | **`True`** / `0` non-manifold edges | `STL` |

## 4. Dimensioned Drawings & Isometric Views

![Dimensioned Top, Front, Side and Section A-A drawing of XY_Joiner_8mm_v1.1](images/XY_Joiner_8mm_v1.1_drawing.png)

![Solid shaded dual-angle isometric views of XY_Joiner_8mm_v1.1](images/XY_Joiner_8mm_v1.1_iso.png)

## 5. Measured Features (Every Detected Loop, Cradle, Wall & Chamfer)

### 5.1 Holes, Hex Nut Traps & Slots / Pockets (Dense Orthogonal Slicing)

| ID | Type | Axis | Center (mm) | Measured Size | Depth & Span (mm) | Thru/Blind | Likely Design Intent (Tag) | Source |
|---|---|---|---|---|---|---|---|---|
| `F1` | Circular hole/bore | `X` | Y=`-18.75`, Z=`6.00` | Ø`3.50` mm | `5.01` (`-8.26..-3.25`) | Blind / internal | M3 clearance (3.2–3.4 mm) (`STD`) | `STL` |
| `F2` | Slot / pocket / inner loop | `X` | Y=`-7.25`, Z=`17.75` | `9.00 × 17.50` mm | `1.75` (`2.50..4.26`) | Blind / internal | M5 SHCS head counterbore (Ø8.5–9.5 mm) / Ø9 pocket (`EST`) | `STL` |
| `F3` | Slot / pocket / inner loop | `X` | Y=`-7.25`, Z=`17.75` | `9.00 × 17.50` mm | `3.25` (`7.76..11.01`) | Blind / internal | M5 SHCS head counterbore (Ø8.5–9.5 mm) / Ø9 pocket (`EST`) | `STL` |
| `F4` | Slot / pocket / inner loop | `X` | Y=`6.25`, Z=`13.50` | `12.50 × 9.00` mm | `13.77` (`-11.01..2.75`) | Blind / internal | M5 SHCS head counterbore (Ø8.5–9.5 mm) / Ø9 pocket (`EST`) | `STL` |
| `F5` | Slot / pocket / inner loop | `X` | Y=`6.25`, Z=`16.00` | `12.50 × 14.00` mm | `1.50` (`2.75..4.26`) | Blind / internal | Ø12 mm smooth rod / probe bore (+clearance) (`STD`) | `STL` |
| `F6` | Slot / pocket / inner loop | `X` | Y=`6.25`, Z=`16.00` | `12.50 × 14.00` mm | `3.25` (`7.76..11.01`) | Blind / internal | Ø12 mm smooth rod / probe bore (+clearance) (`STD`) | `STL` |
| `F7` | Circular hole/bore | `X` | Y=`18.75`, Z=`6.00` | Ø`3.50` mm | `10.26` (`-8.26..2.00`) | Blind / internal | M3 clearance (3.2–3.4 mm) (`STD`) | `STL` |
| `F8` | Circular hole/bore | `Y` | X=`-6.00`, Z=`31.75` | Ø`3.50` mm | `3.00` (`0.00..3.00`) | Blind / internal | M3 clearance (3.2–3.4 mm) (`STD`) | `STL` |
| `F9` | Circular hole/bore | `Y` | X=`6.00`, Z=`18.75` | Ø`3.50` mm | `3.00` (`-14.51..-11.51`) | Blind / internal | M3 clearance (3.2–3.4 mm) (`STD`) | `STL` |
| `F10` | Circular hole/bore | `Z` | X=`-15.25`, Y=`-11.25` | Ø`3.30` mm | `8.74` (`-2.25..6.49`) | Blind / internal | M3 clearance (3.2–3.4 mm) (`STD`) | `STL` |
| `F11` | Circular hole/bore | `Z` | X=`-15.25`, Y=`11.25` | Ø`3.30` mm | `8.26` (`-1.77..6.49`) | Blind / internal | M3 clearance (3.2–3.4 mm) (`STD`) | `STL` |
| `F12` | Circular hole/bore | `Z` | X=`15.25`, Y=`-11.25` | Ø`3.30` mm | `8.74` (`-2.25..6.49`) | Blind / internal | M3 clearance (3.2–3.4 mm) (`STD`) | `STL` |
| `F13` | Circular hole/bore | `Z` | X=`15.25`, Y=`11.25` | Ø`3.30` mm | `8.26` (`-1.77..6.49`) | Blind / internal | M3 clearance (3.2–3.4 mm) (`STD`) | `STL` |

### 5.2 Partial Cylindrical Cradles, Rod Seats & Large Fillets

| ID | Surface | Axis | Center (mm) | Measured Ø (R) | Axial Span (mm) | Coverage | Fit RMSE | Source |
|---|---|---|---|---|---|---|---|---|
| `C1` | Concave cradle/bore | `X` | Y=`-0.00`, Z=`-2.25` | Ø`15.45` (`R=7.73`) | `40.00` (`-20.00..20.00`) | `79.5°` | `0.000` | `STL` |
| `C2` | Concave cradle/bore | `X` | Y=`0.00`, Z=`-2.25` | Ø`15.45` (`R=7.73`) | `40.00` (`-20.00..20.00`) | `78.7°` | `0.000` | `STL` |
| `C3` | Concave cradle/bore | `Z` | X=`-0.00`, Y=`-25.75` | Ø`8.30` (`R=4.15`) | `16.50` (`-2.25..14.25`) | `80.5°` | `0.000` | `STL` |
| `C4` | Concave cradle/bore | `Z` | X=`0.00`, Y=`-25.75` | Ø`8.30` (`R=4.15`) | `16.50` (`-2.25..14.25`) | `80.7°` | `0.000` | `STL` |
| `C5` | Concave cradle/bore | `Z` | X=`-0.00`, Y=`-25.75` | Ø`8.30` (`R=4.15`) | `16.50` (`-2.25..14.25`) | `80.1°` | `0.000` | `STL` |
| `C6` | Concave cradle/bore | `Z` | X=`0.00`, Y=`25.75` | Ø`8.30` (`R=4.15`) | `16.00` (`-1.75..14.25`) | `80.4°` | `0.000` | `STL` |
| `C7` | Concave cradle/bore | `Z` | X=`0.00`, Y=`25.75` | Ø`8.30` (`R=4.15`) | `16.00` (`-1.75..14.25`) | `79.9°` | `0.000` | `STL` |
| `C8` | Concave cradle/bore | `Z` | X=`-0.00`, Y=`25.75` | Ø`8.30` (`R=4.15`) | `16.00` (`-1.75..14.25`) | `80.4°` | `0.000` | `STL` |

### 5.3 Major Axis-Aligned Planar Faces (Walls, Flanges & Steps)

| Facing | Plane Coordinate | Area | Bounding Span (mm) | Source |
|---|---|---|---|---|
| `+X` | `X = 11.00` mm | `504.7` mm² | `X[11.0..11.0] Y[-14.5..14.5] Z[6.5..36.8]` | `STL` |
| `+X` | `X = 8.25` mm | `337.0` mm² | `X[8.2..8.2] Y[-25.9..25.9] Z[-2.2..14.2]` | `STL` |
| `+X` | `X = -5.50` mm | `148.5` mm² | `X[-5.5..-5.5] Y[-11.8..-2.8] Z[9.0..25.5]` | `STL` |
| `-X` | `X = -11.00` mm | `450.8` mm² | `X[-11.0..-11.0] Y[-14.5..14.5] Z[6.5..36.8]` | `STL` |
| `-X` | `X = -8.25` mm | `336.5` mm² | `X[-8.2..-8.2] Y[-25.9..25.9] Z[-2.2..14.2]` | `STL` |
| `-X` | `X = 2.60` mm | `264.9` mm² | `X[2.6..2.6] Y[-11.8..11.8] Z[21.0..36.8]` | `STL` |
| `+Y` | `Y = 14.50` mm | `772.4` mm² | `X[-17.0..17.0] Y[14.5..14.5] Z[-1.8..36.8]` | `STL` |
| `+Y` | `Y = -11.75` mm | `409.9` mm² | `X[-11.0..11.0] Y[-11.8..-11.8] Z[9.0..36.8]` | `STL` |
| `+Y` | `Y = -0.00` mm | `229.6` mm² | `X[-11.0..11.0] Y[-0.0..0.0] Z[9.0..23.0]` | `STL` |
| `-Y` | `Y = -14.50` mm | `784.3` mm² | `X[-17.0..17.0] Y[-14.5..-14.5] Z[-2.2..36.8]` | `STL` |
| `-Y` | `Y = -2.75` mm | `256.9` mm² | `X[-5.5..11.0] Y[-2.8..-2.8] Z[9.0..26.5]` | `STL` |
| `-Y` | `Y = 12.50` mm | `239.2` mm² | `X[-11.0..11.0] Y[12.5..12.5] Z[9.0..23.0]` | `STL` |
| `+Z` | `Z = 9.00` mm | `711.5` mm² | `X[-20.0..20.0] Y[-11.8..12.5] Z[9.0..9.0]` | `STL` |
| `+Z` | `Z = 14.25` mm | `446.7` mm² | `X[-8.2..8.2] Y[-34.0..34.0] Z[14.2..14.2]` | `STL` |
| `+Z` | `Z = 36.75` mm | `355.8` mm² | `X[-11.0..11.0] Y[-14.5..14.5] Z[36.8..36.8]` | `STL` |
| `-Z` | `Z = -2.25` mm | `843.0` mm² | `X[-20.0..20.0] Y[-34.0..33.5] Z[-2.2..-2.2]` | `STL` |
| `-Z` | `Z = 18.00` mm | `171.9` mm² | `X[-11.0..2.8] Y[-0.0..12.5] Z[18.0..18.0]` | `STL` |
| `-Z` | `Z = 23.00` mm | `103.1` mm² | `X[2.8..11.0] Y[0.0..12.5] Z[23.0..23.0]` | `STL` |

### 5.4 Major Angled Planar Faces (Chamfers, Gussets & Ramps)

| Center (X, Y, Z mm) | Unit Normal | Angle from Z | Area | Source |
|---|---|---|---|---|
| `0.00, 1.53, 5.32` | `[0.0, -0.199, -0.98]` | `11.5°` | `36.4` mm² | `STL` |
| `-0.01, 0.04, 5.53` | `[0.0, 0.099, -0.995]` | `5.7°` | `31.6` mm² | `STL` |
| `0.01, -0.10, 5.54` | `[0.0, -0.095, -0.995]` | `5.5°` | `30.4` mm² | `STL` |
| `0.00, -1.51, 5.32` | `[0.0, 0.195, -0.981]` | `11.2°` | `30.3` mm² | `STL` |
| `0.00, -3.13, 4.81` | `[0.0, 0.405, -0.914]` | `23.9°` | `30.3` mm² | `STL` |
| `0.00, -3.81, 4.47` | `[0.0, 0.493, -0.87]` | `29.5°` | `30.3` mm² | `STL` |
| `0.00, -4.75, 3.84` | `[0.0, 0.615, -0.788]` | `38.0°` | `30.3` mm² | `STL` |
| `0.00, -7.57, -0.74` | `[0.0, 0.981, -0.195]` | `78.8°` | `30.3` mm² | `STL` |

## 6. Reference Photos

- [`references/photos/my_printer/WhatsApp Image 2026-12-29 at 9.29.15 PM.jpeg`](../../references/photos/my_printer/WhatsApp%20Image%202026-12-29%20at%209.29.15%20PM.jpeg)
- [`references/photos/tech2c_original/Left_XY_Joiner.jpg`](../../references/photos/tech2c_original/Left_XY_Joiner.jpg)
- [`references/photos/tech2c_original/Right_XY_Joiner.jpg`](../../references/photos/tech2c_original/Right_XY_Joiner.jpg)
- [`references/photos/tech2c_original/Left_XY_Joiner_rear.jpg`](../../references/photos/tech2c_original/Left_XY_Joiner_rear.jpg)

## 7. Suggested SolidCraft Modelling Order & Editable Parameters

### Modelling Order
1. Main Y-bearing cradle body (`40.0 × 68.0 mm` footprint) with `Ø15.45 mm` semicylindrical cradle along `X` (or `Y` in assembly) and `4× Ø3.3 mm` clamp bolt bosses matching `XY_Clamp_v1.1`.
2. Two vertical X-rod socket towers spaced `51.50 mm` apart (measured across the two `Ø8.3 mm` blind rod bores — verify exact depth vs `19 mm`).
3. Two offset idler-bearing towers with `Ø3.5 mm` axle bores and belt-clearance pockets (`9 mm` tall pockets matching `F623ZZ` stacked pair width + flange clearance).

### Recommended Editable Parameters (for Parametric Rebuild / Web Configurator)
- `x_rod_d` (`8.00 mm` + clearance) — swappable 8 vs 10 mm X rods (unifies `XY_Joiner_8mm_v1.1` & `XY_Joiner_v1.1`!)
- `x_rod_pitch` (`51.50 mm`) — matches `X_Carriage_v1.2`
- `y_bearing_od` (`15.45 mm`) — matches `LM8LUU` / printed bushing
- `belt_plane_gap` (`13.00–14.00 mm`) — resolve `1.00 mm` mismatch vs `XY_Idler` (`14.00 mm`)!

## 8. Critical Fits, Print Orientation & Open Questions

- **Critical fits:** Critical: X-rod bore fit (`8.2–8.3 mm` for 8 mm steel rod), `51.50 mm` X-rod pitch (matches `X_Carriage_v1.2`), and idler pocket height (fix the `0.707 mm³` `F623ZZ` flange graze during parametric rebuild).
- **Print orientation:** Flat bottom face on build plate (matches STL); zero supports.
- **Open questions:**
- Resolve `1.00 mm` belt-plane gap vs `XY_Idler` (`13.00 mm` vs `14.00 mm`).
- Verify exact physical X-rod socket depth inside `XY_Joiner_8mm_v1.1` (`19 mm` assumed in assembly).

## 9. Acceptance Checks (Target Rebuild vs. Source STL)

| Check | Target Value | Allowed Tolerance |
|---|---|---|
| Bounding box (`ΔX × ΔY × ΔZ`) | `40.00 × 68.00 × 39.00 mm` | `±0.05 mm` per axis |
| Volume | `23,686.4 mm³` | `±1.0%` (`23,449.5..23,923.3 mm³`) |
| Primary holes / bores | `X` (-18.75, 6.00) Ø3.50, `X` (18.75, 6.00) Ø3.50, `Y` (-6.00, 31.75) Ø3.50, `Y` (6.00, 18.75) Ø3.50, `Z` (-15.25, -11.25) Ø3.30, `Z` (-15.25, 11.25) Ø3.30 | Center `±0.05 mm`, Ø `±0.05 mm` |
| Max surface deviation vs. STL | `original/community/XY_Joiner_8mm_v1.1.stl` | **`≤ 0.10 mm`** (95th pct `≤ 0.05 mm`; excl. intentional bug-fixes like non-manifold repair) |
| Watertightness | Single closed solid | `closed = true`, `0` non-manifold edges |

*Self-test note:* Primary envelope, plane heights, bore diameters, centers, and cross-section profile are fully specified across Sections 3–5 and both embedded images. Minor decorative corner radii `< 1.5 mm` not flagged in §5.2 should be matched visually against the Top/Front/Side drawings (`images/XY_Joiner_8mm_v1.1_drawing.png`) and verified by the `≤ 0.10 mm` surface-deviation check.
