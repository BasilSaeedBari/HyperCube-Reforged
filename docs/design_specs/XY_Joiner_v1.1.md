# XY-004 — `XY_Joiner_v1.1` Design Spec

> **Status / Qty:** `0 (legacy 10 mm X-rod variant, mesh-only)` | **Source STL:** `original/tech2c/stl/XY_Joiner_v1.1.stl` | **Existing `.sc` counterpart:** `*(none — mesh-only)*` | **Tag baseline:** `STL` (measured by `Vernier` via `trimesh`)

---

## 1. Purpose, Location & Mating Hardware

- **Purpose:** Same structural role as `XY_Joiner_8mm_v1.1`, bored for `10.0 mm` X tubes (`10.30 mm` bore) instead of `8.0 mm` X rods. Keep as reference/parameter preset when rebuilding `XY_Joiner` parametrically!
- **Location in printer:** Tech2C original equivalent of `XY_Joiner_8mm_v1.1` for `10 mm` X tubes.
- **Mating parts & hardware:**
- `2× X tubes` (`Ø10 mm`, `10.30 mm` bore)
- `XY_Clamp_v1.1`
- `HW-LM8LUU` (`Ø15.45 mm` cradle)
- `4× F623ZZ` idlers
- **Inferred / unconfirmed details:** Superseded on user's physical printer by `XY_Joiner_8mm_v1.1` (confirmed 8 mm X rods).

## 2. Source Metadata & Coordinate Frame

| Field | Value | Source |
|---|---|---|
| Source file | `original/tech2c/stl/XY_Joiner_v1.1.stl` | `STL` |
| SHA-256 | `24200a23f24424dbd795d4dad1946f630660ba8b0ccd386f132b285faf181150` | `STL` |
| Licence | unknown — verify upstream Tech2C (Thingiverse 1752766) | `DIM` |
| Units | `mm` (verified vs. standard fasteners / rods / 2020) | `STD`/`STL` |
| Origin | `[0, 0, 0]` = native STL coordinate origin (bbox min `[-20.00, -34.00, -2.25]` mm) | `STL` |
| Axes | Right-handed (`+X`, `+Y`, `+Z` as stored in STL; print bed rests at `Z = -2.25 mm`) | `STL` |
| Converted-mesh `.sc` | `*(none — mesh-only)*` (`0` user parameters if converted mesh) | `CAD` |

## 3. Global Mesh Properties

| Property | Measured Value | Source |
|---|---|---|
| Bounding box min (`X, Y, Z`) | `[-20.00, -34.00, -2.25] mm` | `STL` |
| Bounding box max (`X, Y, Z`) | `[20.00, 34.00, 36.75] mm` | `STL` |
| Extents (`ΔX × ΔY × ΔZ`) | **`40.00 × 68.00 × 39.00 mm`** | `STL` |
| Volume | **`22,775.0 mm³`** (`22.77 cm³`) | `STL` |
| Surface area | `13,180.5 mm²` | `STL` |
| Center of mass | `[0.21, -0.18, 12.06] mm` | `STL` |
| Triangles / vertices | `13,288` tris / `6,618` verts | `STL` |
| Shells / Euler | `1` shell(s) / Euler `-26` | `STL` |
| Watertight / non-manifold edges | **`True`** / `0` non-manifold edges | `STL` |

## 4. Dimensioned Drawings & Isometric Views

![Dimensioned Top, Front, Side and Section A-A drawing of XY_Joiner_v1.1](images/XY_Joiner_v1.1_drawing.png)

![Solid shaded dual-angle isometric views of XY_Joiner_v1.1](images/XY_Joiner_v1.1_iso.png)

## 5. Measured Features (Every Detected Loop, Cradle, Wall & Chamfer)

### 5.1 Holes, Hex Nut Traps & Slots / Pockets (Dense Orthogonal Slicing)

| ID | Type | Axis | Center (mm) | Measured Size | Depth & Span (mm) | Thru/Blind | Likely Design Intent (Tag) | Source |
|---|---|---|---|---|---|---|---|---|
| `F1` | Circular hole/bore | `X` | Y=`-18.75`, Z=`6.00` | Ø`3.50` mm | `4.51` (`-8.26..-3.75`) | Blind / internal | M3 clearance (3.2–3.4 mm) (`STD`) | `STL` |
| `F2` | Slot / pocket / inner loop | `X` | Y=`-7.25`, Z=`17.75` | `9.00 × 17.50` mm | `1.75` (`2.50..4.26`) | Blind / internal | M5 SHCS head counterbore (Ø8.5–9.5 mm) / Ø9 pocket (`EST`) | `STL` |
| `F3` | Slot / pocket / inner loop | `X` | Y=`-7.25`, Z=`17.75` | `9.00 × 17.50` mm | `3.25` (`7.76..11.01`) | Blind / internal | M5 SHCS head counterbore (Ø8.5–9.5 mm) / Ø9 pocket (`EST`) | `STL` |
| `F4` | Slot / pocket / inner loop | `X` | Y=`6.25`, Z=`13.50` | `12.50 × 9.00` mm | `13.77` (`-11.01..2.75`) | Blind / internal | M5 SHCS head counterbore (Ø8.5–9.5 mm) / Ø9 pocket (`EST`) | `STL` |
| `F5` | Slot / pocket / inner loop | `X` | Y=`6.25`, Z=`16.00` | `12.50 × 14.00` mm | `1.50` (`2.75..4.26`) | Blind / internal | Ø12 mm smooth rod / probe bore (+clearance) (`STD`) | `STL` |
| `F6` | Slot / pocket / inner loop | `X` | Y=`6.25`, Z=`16.00` | `12.50 × 14.00` mm | `3.25` (`7.76..11.01`) | Blind / internal | Ø12 mm smooth rod / probe bore (+clearance) (`STD`) | `STL` |
| `F7` | Circular hole/bore | `X` | Y=`18.75`, Z=`6.00` | Ø`3.50` mm | `10.76` (`-8.26..2.50`) | Blind / internal | M3 clearance (3.2–3.4 mm) (`STD`) | `STL` |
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
| `C3` | Concave cradle/bore | `Z` | X=`0.00`, Y=`-25.75` | Ø`10.30` (`R=5.15`) | `16.50` (`-2.25..14.25`) | `80.8°` | `0.000` | `STL` |
| `C4` | Concave cradle/bore | `Z` | X=`0.00`, Y=`-25.75` | Ø`10.30` (`R=5.15`) | `16.50` (`-2.25..14.25`) | `80.6°` | `0.000` | `STL` |
| `C5` | Concave cradle/bore | `Z` | X=`-0.00`, Y=`-25.75` | Ø`10.30` (`R=5.15`) | `16.50` (`-2.25..14.25`) | `80.6°` | `0.000` | `STL` |
| `C6` | Concave cradle/bore | `Z` | X=`0.00`, Y=`25.75` | Ø`10.30` (`R=5.15`) | `16.00` (`-1.75..14.25`) | `80.3°` | `0.000` | `STL` |
| `C7` | Concave cradle/bore | `Z` | X=`0.00`, Y=`25.75` | Ø`10.30` (`R=5.15`) | `16.00` (`-1.75..14.25`) | `80.2°` | `0.000` | `STL` |
| `C8` | Concave cradle/bore | `Z` | X=`0.00`, Y=`25.75` | Ø`10.30` (`R=5.15`) | `16.00` (`-1.75..14.25`) | `80.2°` | `0.000` | `STL` |
| `C9` | Concave cradle/bore | `X` | Y=`-18.75`, Z=`6.00` | Ø`3.50` (`R=1.75`) | `10.75` (`-2.50..8.25`) | `78.7°` | `0.000` | `STL` |
| `C10` | Concave cradle/bore | `X` | Y=`-18.75`, Z=`6.00` | Ø`3.50` (`R=1.75`) | `10.75` (`-2.50..8.25`) | `78.7°` | `0.000` | `STL` |
| `C11` | Concave cradle/bore | `X` | Y=`18.75`, Z=`6.00` | Ø`3.50` (`R=1.75`) | `10.75` (`-8.25..2.50`) | `78.7°` | `0.000` | `STL` |
| `C12` | Concave cradle/bore | `X` | Y=`18.75`, Z=`6.00` | Ø`3.50` (`R=1.75`) | `10.75` (`-8.25..2.50`) | `78.7°` | `0.000` | `STL` |
| `C13` | Concave cradle/bore | `X` | Y=`-18.75`, Z=`6.00` | Ø`3.50` (`R=1.75`) | `10.75` (`-2.50..8.25`) | `78.7°` | `0.000` | `STL` |
| `C14` | Concave cradle/bore | `X` | Y=`-18.75`, Z=`6.00` | Ø`3.50` (`R=1.75`) | `10.75` (`-2.50..8.25`) | `78.7°` | `0.000` | `STL` |
| `C15` | Concave cradle/bore | `X` | Y=`18.75`, Z=`6.00` | Ø`3.50` (`R=1.75`) | `10.75` (`-8.25..2.50`) | `78.7°` | `0.000` | `STL` |
| `C16` | Concave cradle/bore | `X` | Y=`18.75`, Z=`6.00` | Ø`3.50` (`R=1.75`) | `10.75` (`-8.25..2.50`) | `78.7°` | `0.000` | `STL` |

### 5.3 Major Axis-Aligned Planar Faces (Walls, Flanges & Steps)

| Facing | Plane Coordinate | Area | Bounding Span (mm) | Source |
|---|---|---|---|---|
| `+X` | `X = 11.00` mm | `504.7` mm² | `X[11.0..11.0] Y[-14.5..14.5] Z[6.5..36.8]` | `STL` |
| `+X` | `X = 8.25` mm | `337.0` mm² | `X[8.2..8.2] Y[-25.9..25.9] Z[-2.2..14.2]` | `STL` |
| `+X` | `X = -5.50` mm | `148.5` mm² | `X[-5.5..-5.5] Y[-11.8..-2.8] Z[9.0..25.5]` | `STL` |
| `-X` | `X = -11.00` mm | `450.8` mm² | `X[-11.0..-11.0] Y[-14.5..14.5] Z[6.5..36.8]` | `STL` |
| `-X` | `X = -8.25` mm | `336.5` mm² | `X[-8.2..-8.2] Y[-25.9..25.9] Z[-2.2..14.2]` | `STL` |
| `-X` | `X = 2.60` mm | `264.9` mm² | `X[2.6..2.6] Y[-11.8..11.8] Z[21.0..36.8]` | `STL` |
| `+Y` | `Y = 14.50` mm | `764.4` mm² | `X[-17.0..17.0] Y[14.5..14.5] Z[-1.8..36.8]` | `STL` |
| `+Y` | `Y = -11.75` mm | `409.9` mm² | `X[-11.0..11.0] Y[-11.8..-11.8] Z[9.0..36.8]` | `STL` |
| `+Y` | `Y = -0.00` mm | `229.6` mm² | `X[-11.0..11.0] Y[-0.0..0.0] Z[9.0..23.0]` | `STL` |
| `-Y` | `Y = -14.50` mm | `776.0` mm² | `X[-17.0..17.0] Y[-14.5..-14.5] Z[-2.2..36.8]` | `STL` |
| `-Y` | `Y = -2.75` mm | `256.9` mm² | `X[-5.5..11.0] Y[-2.8..-2.8] Z[9.0..26.5]` | `STL` |
| `-Y` | `Y = 12.50` mm | `239.2` mm² | `X[-11.0..11.0] Y[12.5..12.5] Z[9.0..23.0]` | `STL` |
| `+Z` | `Z = 9.00` mm | `711.5` mm² | `X[-20.0..20.0] Y[-11.8..12.5] Z[9.0..9.0]` | `STL` |
| `+Z` | `Z = 14.25` mm | `391.5` mm² | `X[-8.2..8.2] Y[-34.0..34.0] Z[14.2..14.2]` | `STL` |
| `+Z` | `Z = 36.75` mm | `355.8` mm² | `X[-11.0..11.0] Y[-14.5..14.5] Z[36.8..36.8]` | `STL` |
| `-Z` | `Z = -2.25` mm | `786.0` mm² | `X[-20.0..20.0] Y[-34.0..33.5] Z[-2.2..-2.2]` | `STL` |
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

- [`references/photos/tech2c_original/Left_XY_Joiner.jpg`](../../references/photos/tech2c_original/Left_XY_Joiner.jpg)
- [`references/photos/tech2c_original/Right_XY_Joiner.jpg`](../../references/photos/tech2c_original/Right_XY_Joiner.jpg)
- [`references/photos/tech2c_original/Left_XY_Joiner_rear.jpg`](../../references/photos/tech2c_original/Left_XY_Joiner_rear.jpg)

## 7. Suggested SolidCraft Modelling Order & Editable Parameters

### Modelling Order
1. Rebuild as a **single parametric model** shared with `XY_Joiner_8mm_v1.1` — simply drive `x_rod_d = 10.0 mm` (vs `8.0 mm`)!

### Recommended Editable Parameters (for Parametric Rebuild / Web Configurator)
- `x_rod_d` (`10.0 mm` preset vs `8.0 mm` preset)
- `x_rod_pitch` (`51.50 mm`)
- `y_bearing_od` (`15.45 mm`)
- `belt_plane_gap` (`13.00 mm` measured; align to `14.00 mm`?)

## 8. Critical Fits, Print Orientation & Open Questions

- **Critical fits:** Bore `10.30 mm` for `10 mm` aluminum/carbon tube; `13.00 mm` idler gap vs `XY_Idler`'s `14.00 mm`.
- **Print orientation:** Flat bottom face on build plate; no supports.
- **Open questions:**
- Verify whether future web configurator should unify `XY_Joiner_v1.1` and `XY_Joiner_8mm_v1.1` into one parametric `XY_Joiner.sc` with `x_rod_d` selector (recommended).

## 9. Acceptance Checks (Target Rebuild vs. Source STL)

| Check | Target Value | Allowed Tolerance |
|---|---|---|
| Bounding box (`ΔX × ΔY × ΔZ`) | `40.00 × 68.00 × 39.00 mm` | `±0.05 mm` per axis |
| Volume | `22,775.0 mm³` | `±1.0%` (`22,547.2..23,002.8 mm³`) |
| Primary holes / bores | `X` (-18.75, 6.00) Ø3.50, `X` (18.75, 6.00) Ø3.50, `Y` (-6.00, 31.75) Ø3.50, `Y` (6.00, 18.75) Ø3.50, `Z` (-15.25, -11.25) Ø3.30, `Z` (-15.25, 11.25) Ø3.30 | Center `±0.05 mm`, Ø `±0.05 mm` |
| Max surface deviation vs. STL | `original/tech2c/stl/XY_Joiner_v1.1.stl` | **`≤ 0.10 mm`** (95th pct `≤ 0.05 mm`; excl. intentional bug-fixes like non-manifold repair) |
| Watertightness | Single closed solid | `closed = true`, `0` non-manifold edges |

*Self-test note:* Primary envelope, plane heights, bore diameters, centers, and cross-section profile are fully specified across Sections 3–5 and both embedded images. Minor decorative corner radii `< 1.5 mm` not flagged in §5.2 should be matched visually against the Top/Front/Side drawings (`images/XY_Joiner_v1.1_drawing.png`) and verified by the `≤ 0.10 mm` surface-deviation check.
