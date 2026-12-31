# EL-RAMPS-MNT — `RAMPS_mount` Design Spec

> **Status / Qty:** `1 (active)` | **Source STL:** `original/community/RAMPS_mount.stl` | **Existing `.sc` counterpart:** `cad/as_built/printed_parts/RAMPS_mount.sc` | **Tag baseline:** `STL` (measured by `Vernier` via `trimesh`)

---

## 1. Purpose, Location & Mating Hardware

- **Purpose:** Snap-fit open bracket holding the Arduino Mega + RAMPS 1.4 board stack vertically beside the rear corner.
- **Location in printer:** Rear-right vertical 2020 column (`+Y` outer face, top `Z = 235 mm EST`).
- **Mating parts & hardware:**
- `Rail_2020_Z:4` (`2× M3×10`, `Ø3.5 mm` holes w/ `Ø10 mm` counterbore — **NOT M5!**)
- `Arduino Mega + RAMPS 1.4` (`53.3 mm` PCB width)
- **Inferred / unconfirmed details:** Confirmed pink bracket holding blue RAMPS/Mega in `9.29.16 PM (1).jpeg` and `9.29.15 PM (1).jpeg`. Vertical Z height is `EST`.

## 2. Source Metadata & Coordinate Frame

| Field | Value | Source |
|---|---|---|
| Source file | `original/community/RAMPS_mount.stl` | `STL` |
| SHA-256 | `c1ee4836c0ca36e93d13b15ef54af21030f03962db5780dda8c2b9a1ea990491` | `STL` |
| Licence | unknown — verify upstream source | `DIM` |
| Units | `mm` (verified vs. standard fasteners / rods / 2020) | `STD`/`STL` |
| Origin | `[0, 0, 0]` = native STL coordinate origin (bbox min `[-9.00, -111.00, 0.00]` mm) | `STL` |
| Axes | Right-handed (`+X`, `+Y`, `+Z` as stored in STL; print bed rests at `Z = 0.00 mm`) | `STL` |
| Converted-mesh `.sc` | `cad/as_built/printed_parts/RAMPS_mount.sc` (`0` user parameters if converted mesh) | `CAD` |

## 3. Global Mesh Properties

| Property | Measured Value | Source |
|---|---|---|
| Bounding box min (`X, Y, Z`) | `[-9.00, -111.00, 0.00] mm` | `STL` |
| Bounding box max (`X, Y, Z`) | `[53.30, 5.00, 20.50] mm` | `STL` |
| Extents (`ΔX × ΔY × ΔZ`) | **`62.30 × 116.00 × 20.50 mm`** | `STL` |
| Volume | **`20,349.6 mm³`** (`20.35 cm³`) | `STL` |
| Surface area | `13,962.3 mm²` | `STL` |
| Center of mass | `[11.29, -65.09, 7.66] mm` | `STL` |
| Triangles / vertices | `4,980` tris / `2,464` verts | `STL` |
| Shells / Euler | `1` shell(s) / Euler `-26` | `STL` |
| Watertight / non-manifold edges | **`True`** / `0` non-manifold edges | `STL` |

## 4. Dimensioned Drawings & Isometric Views

![Dimensioned Top, Front, Side and Section A-A drawing of RAMPS_mount](images/RAMPS_mount_drawing.png)

![Solid shaded dual-angle isometric views of RAMPS_mount](images/RAMPS_mount_iso.png)

## 5. Measured Features (Every Detected Loop, Cradle, Wall & Chamfer)

### 5.1 Holes, Hex Nut Traps & Slots / Pockets (Dense Orthogonal Slicing)

| ID | Type | Axis | Center (mm) | Measured Size | Depth & Span (mm) | Thru/Blind | Likely Design Intent (Tag) | Source |
|---|---|---|---|---|---|---|---|---|
| `F1` | Slot / pocket / inner loop | `X` | Y=`-91.00`, Z=`10.00` | `10.00 × 6.50` mm | `4.98` (`-9.00..-4.02`) | Blind / internal | M3 SHCS head / M3 nut pocket / 6 mm boss (`EST`) | `STL` |
| `F2` | Slot / pocket / inner loop | `X` | Y=`-20.00`, Z=`10.00` | `10.00 × 6.50` mm | `4.98` (`-9.00..-4.02`) | Blind / internal | M3 SHCS head / M3 nut pocket / 6 mm boss (`EST`) | `STL` |
| `F3` | Slot / pocket / inner loop | `Y` | X=`1.12`, Z=`17.38` | `10.25 × 3.25` mm | `5.00` (`-72.26..-67.26`) | Blind / internal | M3 clearance (3.2–3.4 mm) (`STD`) | `STL` |
| `F4` | Slot / pocket / inner loop | `Y` | X=`1.12`, Z=`17.38` | `10.25 × 3.25` mm | `5.00` (`-15.23..-10.23`) | Blind / internal | M3 clearance (3.2–3.4 mm) (`STD`) | `STL` |
| `F5` | Slot / pocket / inner loop | `Y` | X=`4.00`, Z=`10.25` | `16.00 × 10.50` mm | `5.00` (`-72.26..-67.26`) | Blind / internal | Ø10 mm smooth rod / T8 barrel bore (`STD`) | `STL` |
| `F6` | Slot / pocket / inner loop | `Y` | X=`4.00`, Z=`10.25` | `16.00 × 10.50` mm | `4.75` (`-14.98..-10.23`) | Blind / internal | Ø10 mm smooth rod / T8 barrel bore (`STD`) | `STL` |
| `F7` | Slot / pocket / inner loop | `Y` | X=`33.50`, Z=`10.00` | `10.00 × 6.50` mm | `4.98` (`-111.00..-106.02`) | Blind / internal | M3 SHCS head / M3 nut pocket / 6 mm boss (`EST`) | `STL` |
| `F8` | Slot / pocket / inner loop | `Y` | X=`39.50`, Z=`10.25` | `16.00 × 10.50` mm | `5.00` (`-72.26..-67.26`) | Blind / internal | Ø10 mm smooth rod / T8 barrel bore (`STD`) | `STL` |
| `F9` | Slot / pocket / inner loop | `Y` | X=`39.50`, Z=`10.25` | `16.00 × 10.50` mm | `5.00` (`-15.23..-10.23`) | Blind / internal | Ø10 mm smooth rod / T8 barrel bore (`STD`) | `STL` |
| `F10` | Slot / pocket / inner loop | `Y` | X=`42.38`, Z=`17.38` | `10.25 × 3.25` mm | `5.00` (`-72.26..-67.26`) | Blind / internal | M3 clearance (3.2–3.4 mm) (`STD`) | `STL` |
| `F11` | Slot / pocket / inner loop | `Y` | X=`42.38`, Z=`17.38` | `10.25 × 3.25` mm | `5.00` (`-15.23..-10.23`) | Blind / internal | M3 clearance (3.2–3.4 mm) (`STD`) | `STL` |
| `F12` | Circular hole/bore | `Z` | X=`-0.00`, Y=`-82.50` | Ø`3.50` mm | `4.99` (`0.00..4.99`) | Blind / internal | M3 clearance (3.2–3.4 mm) (`STD`) | `STL` |
| `F13` | Circular hole/bore | `Z` | X=`0.00`, Y=`-0.00` | Ø`3.50` mm | `4.99` (`0.00..4.99`) | Blind / internal | M3 clearance (3.2–3.4 mm) (`STD`) | `STL` |
| `F14` | Circular hole/bore | `Z` | X=`48.30`, Y=`-81.20` | Ø`3.50` mm | `4.99` (`0.00..4.99`) | Blind / internal | M3 clearance (3.2–3.4 mm) (`STD`) | `STL` |

### 5.2 Partial Cylindrical Cradles, Rod Seats & Large Fillets

| ID | Surface | Axis | Center (mm) | Measured Ø (R) | Axial Span (mm) | Coverage | Fit RMSE | Source |
|---|---|---|---|---|---|---|---|---|
| — | *(None detected above threshold ≥ 60° concave / ≥ 90° convex)* | — | — | — | — | — | — | `STL` |

### 5.3 Major Axis-Aligned Planar Faces (Walls, Flanges & Steps)

| Facing | Plane Coordinate | Area | Bounding Span (mm) | Source |
|---|---|---|---|---|
| `+X` | `X = -4.00` mm | `1549.0` mm² | `X[-4.0..-4.0] Y[-106.0..5.0] Z[0.5..19.0]` | `STL` |
| `+X` | `X = 53.30` mm | `182.1` mm² | `X[53.3..53.3] Y[-111.0..-81.1] Z[0.5..12.0]` | `STL` |
| `+X` | `X = 50.50` mm | `155.0` mm² | `X[50.5..50.5] Y[-72.2..-10.2] Z[5.0..20.5]` | `STL` |
| `-X` | `X = -9.00` mm | `1771.5` mm² | `X[-9.0..-9.0] Y[-111.0..5.0] Z[0.5..17.0]` | `STL` |
| `-X` | `X = 47.50` mm | `122.5` mm² | `X[47.5..47.5] Y[-72.2..-10.2] Z[6.5..19.0]` | `STL` |
| `-X` | `X = 43.30` mm | `119.6` mm² | `X[43.3..43.3] Y[-106.0..-81.1] Z[0.5..10.0]` | `STL` |
| `+Y` | `Y = -106.00` mm | `772.9` mm² | `X[-4.0..53.3] Y[-106.0..-106.0] Z[0.5..17.0]` | `STL` |
| `+Y` | `Y = -67.25` mm | `430.1` mm² | `X[-7.0..50.5] Y[-67.2..-67.2] Z[0.0..20.5]` | `STL` |
| `+Y` | `Y = -10.25` mm | `430.1` mm² | `X[-7.0..50.5] Y[-10.2..-10.2] Z[0.0..20.5]` | `STL` |
| `-Y` | `Y = -111.00` mm | `950.4` mm² | `X[-9.0..53.3] Y[-111.0..-111.0] Z[0.5..17.0]` | `STL` |
| `-Y` | `Y = -15.25` mm | `430.1` mm² | `X[-7.0..50.5] Y[-15.2..-15.2] Z[0.0..20.5]` | `STL` |
| `-Y` | `Y = -72.25` mm | `430.1` mm² | `X[-7.0..50.5] Y[-72.2..-72.2] Z[0.0..20.5]` | `STL` |
| `+Z` | `Z = 17.00` mm | `1078.5` mm² | `X[-9.0..48.3] Y[-111.0..0.0] Z[17.0..17.0]` | `STL` |
| `+Z` | `Z = 5.00` mm | `761.4` mm² | `X[-4.0..53.3] Y[-101.0..5.0] Z[5.0..5.0]` | `STL` |
| `+Z` | `Z = 20.50` mm | `275.0` mm² | `X[-7.0..50.5] Y[-72.2..-10.2] Z[20.5..20.5]` | `STL` |
| `-Z` | `Z = -0.00` mm | `1410.5` mm² | `X[-8.5..52.8] Y[-110.5..4.5] Z[0.0..0.0]` | `STL` |
| `-Z` | `Z = 15.50` mm | `320.0` mm² | `X[-4.0..47.5] Y[-72.2..-10.2] Z[15.5..15.5]` | `STL` |
| `-Z` | `Z = 19.00` mm | `205.0` mm² | `X[-4.0..47.5] Y[-72.2..-10.2] Z[19.0..19.0]` | `STL` |

### 5.4 Major Angled Planar Faces (Chamfers, Gussets & Ramps)

| Center (X, Y, Z mm) | Unit Normal | Angle from Z | Area | Source |
|---|---|---|---|---|
| `-8.75, -53.00, 0.25` | `[-0.707, 0.0, -0.707]` | `45.0°` | `81.7` mm² | `STL` |
| `48.30, -103.50, 7.50` | `[0.0, 0.707, 0.707]` | `45.0°` | `70.7` mm² | `STL` |
| `48.02, -41.25, 2.52` | `[0.707, 0.0, -0.707]` | `45.0°` | `70.0` mm² | `STL` |
| `-4.25, -55.37, 0.25` | `[0.707, 0.0, -0.707]` | `45.0°` | `52.7` mm² | `STL` |
| `22.15, -110.75, 0.25` | `[0.0, -0.707, -0.707]` | `45.0°` | `43.7` mm² | `STL` |
| `50.80, -108.50, 14.50` | `[0.707, 0.0, 0.707]` | `45.0°` | `35.4` mm² | `STL` |
| `-6.50, 2.50, 14.50` | `[0.0, 0.707, 0.707]` | `45.0°` | `35.4` mm² | `STL` |
| `27.25, -41.25, 6.25` | `[-0.707, 0.0, 0.707]` | `45.0°` | `35.4` mm² | `STL` |

## 6. Reference Photos

- [`references/photos/my_printer/WhatsApp Image 2026-12-29 at 9.29.15 PM (1).jpeg`](../../references/photos/my_printer/WhatsApp%20Image%202026-12-29%20at%209.29.15%20PM%20%281%29.jpeg)
- [`references/photos/my_printer/WhatsApp Image 2026-12-29 at 9.29.16 PM (1).jpeg`](../../references/photos/my_printer/WhatsApp%20Image%202026-12-29%20at%209.29.16%20PM%20%281%29.jpeg)

## 7. Suggested SolidCraft Modelling Order & Editable Parameters

### Modelling Order
1. Rear rail mounting spine (`116.0 mm` tall, `20.5 mm` deep) with `2× M3` counterbored holes and side zip-tie slots.
2. Upper and lower snap-in PCB cradle arms (`62.30 mm` total width) with clip retention lips and angled `45°` support chamfers.

### Recommended Editable Parameters (for Parametric Rebuild / Web Configurator)
- `pcb_w` (`53.3 mm` Mega/RAMPS), `pcb_len` (`101.6 mm`)
- `mount_hole_d` (`3.5 mm` M3 or upgrade to `5.3 mm` M5!)
- `mount_pitch` (`82.5 mm` in assembly)

## 8. Critical Fits, Print Orientation & Open Questions

- **Critical fits:** **Watch out:** STL uses `Ø3.5 mm` **M3** rail bolts (with `Ø10 mm` counterbore), NOT M5!
- **Print orientation:** Back/side flat face on bed; no supports.
- **Open questions:**
- Verify upstream source/license.
- Measure exact physical vertical height on rear-right column (`Z_top = 235 mm EST`).

## 9. Acceptance Checks (Target Rebuild vs. Source STL)

| Check | Target Value | Allowed Tolerance |
|---|---|---|
| Bounding box (`ΔX × ΔY × ΔZ`) | `62.30 × 116.00 × 20.50 mm` | `±0.05 mm` per axis |
| Volume | `20,349.6 mm³` | `±1.0%` (`20,146.1..20,553.1 mm³`) |
| Primary holes / bores | `Z` (-0.00, -82.50) Ø3.50, `Z` (0.00, -0.00) Ø3.50, `Z` (48.30, -81.20) Ø3.50 | Center `±0.05 mm`, Ø `±0.05 mm` |
| Max surface deviation vs. STL | `original/community/RAMPS_mount.stl` | **`≤ 0.10 mm`** (95th pct `≤ 0.05 mm`; excl. intentional bug-fixes like non-manifold repair) |
| Watertightness | Single closed solid | `closed = true`, `0` non-manifold edges |

*Self-test note:* Primary envelope, plane heights, bore diameters, centers, and cross-section profile are fully specified across Sections 3–5 and both embedded images. Minor decorative corner radii `< 1.5 mm` not flagged in §5.2 should be matched visually against the Top/Front/Side drawings (`images/RAMPS_mount_drawing.png`) and verified by the `≤ 0.10 mm` surface-deviation check.
