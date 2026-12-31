# HE-004 — `Fan_Duct_v1.2` Design Spec

> **Status / Qty:** `0 (optional / not installed, mesh-only)` | **Source STL:** `original/tech2c/stl/Fan_Duct_v1.2.stl` | **Existing `.sc` counterpart:** `*(none — mesh-only)*` | **Tag baseline:** `STL` (measured by `Vernier` via `trimesh`)

---

## 1. Purpose, Location & Mating Hardware

- **Purpose:** Directs part-cooling airflow from the `5015` blower outlet toward the E3D V6 nozzle tip.
- **Location in printer:** Below `5015` blower outlet on `E3D_mount_v1.1`.
- **Mating parts & hardware:**
- `E3D_mount_v1.1` / `5015` blower
- **Inferred / unconfirmed details:** **Not installed** on user's printer (`9.29.24 PM.jpeg`).

## 2. Source Metadata & Coordinate Frame

| Field | Value | Source |
|---|---|---|
| Source file | `original/tech2c/stl/Fan_Duct_v1.2.stl` | `STL` |
| SHA-256 | `99232b747c93fe5d6fe0c9d6e68c85c8965a68d6bf84cebd4e11f3b5a70726de` | `STL` |
| Licence | unknown — verify upstream Tech2C (Thingiverse 1752766) | `DIM` |
| Units | `mm` (verified vs. standard fasteners / rods / 2020) | `STD`/`STL` |
| Origin | `[0, 0, 0]` = native STL coordinate origin (bbox min `[-17.00, -40.51, 0.00]` mm) | `STL` |
| Axes | Right-handed (`+X`, `+Y`, `+Z` as stored in STL; print bed rests at `Z = 0.00 mm`) | `STL` |
| Converted-mesh `.sc` | `*(none — mesh-only)*` (`0` user parameters if converted mesh) | `CAD` |

## 3. Global Mesh Properties

| Property | Measured Value | Source |
|---|---|---|
| Bounding box min (`X, Y, Z`) | `[-17.00, -40.51, 0.00] mm` | `STL` |
| Bounding box max (`X, Y, Z`) | `[17.00, 17.50, 14.80] mm` | `STL` |
| Extents (`ΔX × ΔY × ΔZ`) | **`34.00 × 58.01 × 14.80 mm`** | `STL` |
| Volume | **`2,943.7 mm³`** (`2.94 cm³`) | `STL` |
| Surface area | `7,097.8 mm²` | `STL` |
| Center of mass | `[-0.00, -10.72, 5.26] mm` | `STL` |
| Triangles / vertices | `2,928` tris / `1,460` verts | `STL` |
| Shells / Euler | `1` shell(s) / Euler `-4` | `STL` |
| Watertight / non-manifold edges | **`True`** / `0` non-manifold edges | `STL` |

## 4. Dimensioned Drawings & Isometric Views

![Dimensioned Top, Front, Side and Section A-A drawing of Fan_Duct_v1.2](images/Fan_Duct_v1.2_drawing.png)

![Solid shaded dual-angle isometric views of Fan_Duct_v1.2](images/Fan_Duct_v1.2_iso.png)

## 5. Measured Features (Every Detected Loop, Cradle, Wall & Chamfer)

### 5.1 Holes, Hex Nut Traps & Slots / Pockets (Dense Orthogonal Slicing)

| ID | Type | Axis | Center (mm) | Measured Size | Depth & Span (mm) | Thru/Blind | Likely Design Intent (Tag) | Source |
|---|---|---|---|---|---|---|---|---|
| `F1` | Slot / pocket / inner loop | `Y` | X=`0.00`, Z=`4.91` | `17.60 × 8.39` mm | `34.28` (`-31.02..3.26`) | Blind / internal | Ø8 mm smooth rod bore (+clearance) (`STD`) | `STL` |
| `F2` | Slot / pocket / inner loop | `Y` | X=`0.00`, Z=`5.29` | `17.60 × 7.61` mm | `2.00` (`-33.03..-31.02`) | Blind / internal | Verify mating feature (`UNKNOWN`) | `STL` |
| `F3` | Slot / pocket / inner loop | `Y` | X=`0.00`, Z=`5.32` | `17.60 × 9.25` mm | `0.75` (`3.26..4.01`) | Blind / internal | M5 SHCS head counterbore (Ø8.5–9.5 mm) / Ø9 pocket (`EST`) | `STL` |
| `F4` | Slot / pocket / inner loop | `Y` | X=`0.00`, Z=`5.72` | `17.60 × 6.77` mm | `1.25` (`-34.28..-33.03`) | Blind / internal | M3 SHCS head / M3 nut pocket / 6 mm boss (`EST`) | `STL` |
| `F5` | Slot / pocket / inner loop | `Y` | X=`0.00`, Z=`5.70` | `17.60 × 10.00` mm | `0.75` (`4.01..4.76`) | Blind / internal | Ø10 mm smooth rod / T8 barrel bore (`STD`) | `STL` |
| `F6` | Slot / pocket / inner loop | `Y` | X=`0.00`, Z=`6.09` | `17.60 × 6.03` mm | `0.75` (`-35.03..-34.28`) | Blind / internal | M3 SHCS head / M3 nut pocket / 6 mm boss (`EST`) | `STL` |
| `F7` | Slot / pocket / inner loop | `Y` | X=`0.00`, Z=`6.07` | `17.60 × 10.75` mm | `0.75` (`4.76..5.51`) | Blind / internal | Verify mating feature (`UNKNOWN`) | `STL` |
| `F8` | Slot / pocket / inner loop | `Y` | X=`0.00`, Z=`6.46` | `17.60 × 5.35` mm | `0.75` (`-35.78..-35.03`) | Blind / internal | M5 clearance (5.3–5.5 mm) (`STD`) | `STL` |
| `F9` | Slot / pocket / inner loop | `Y` | X=`0.00`, Z=`6.45` | `17.60 × 11.50` mm | `0.75` (`5.51..6.26`) | Blind / internal | Verify mating feature (`UNKNOWN`) | `STL` |
| `F10` | Slot / pocket / inner loop | `Y` | X=`0.00`, Z=`6.82` | `17.60 × 12.25` mm | `0.75` (`6.26..7.01`) | Blind / internal | Ø12 mm smooth rod / probe bore (+clearance) (`STD`) | `STL` |
| `F11` | Slot / pocket / inner loop | `Y` | X=`0.00`, Z=`7.39` | `17.60 × 13.37` mm | `10.49` (`7.01..17.50`) | Blind / internal | Verify mating feature (`UNKNOWN`) | `STL` |
| `F12` | Circular hole/bore | `Z` | X=`-13.50`, Y=`-4.00` | Ø`3.00` mm | `4.45` (`0.47..4.92`) | Blind / internal | M3 self-tap / snug clearance (`EST`) | `STL` |
| `F13` | Slot / pocket / inner loop | `Z` | X=`0.00`, Y=`-38.04` | `17.60 × 2.87` mm | `1.24` (`10.62..11.85`) | Blind / internal | M3 self-tap / snug clearance (`EST`) | `STL` |
| `F14` | Slot / pocket / inner loop | `Z` | X=`0.00`, Y=`-37.40` | `17.60 × 2.87` mm | `1.48` (`9.13..10.62`) | Blind / internal | M3 self-tap / snug clearance (`EST`) | `STL` |
| `F15` | Circular hole/bore | `Z` | X=`13.50`, Y=`-4.00` | Ø`3.00` mm | `4.45` (`0.47..4.92`) | Blind / internal | M3 self-tap / snug clearance (`EST`) | `STL` |

### 5.2 Partial Cylindrical Cradles, Rod Seats & Large Fillets

| ID | Surface | Axis | Center (mm) | Measured Ø (R) | Axial Span (mm) | Coverage | Fit RMSE | Source |
|---|---|---|---|---|---|---|---|---|
| — | *(None detected above threshold ≥ 60° concave / ≥ 90° convex)* | — | — | — | — | — | — | `STL` |

### 5.3 Major Axis-Aligned Planar Faces (Walls, Flanges & Steps)

| Facing | Plane Coordinate | Area | Bounding Span (mm) | Source |
|---|---|---|---|---|
| `+X` | `X = 9.50` mm | `573.3` mm² | `X[9.5..9.5] Y[-40.5..17.5] Z[0.0..14.8]` | `STL` |
| `+X` | `X = -8.80` mm | `439.2` mm² | `X[-8.8..-8.8] Y[-39.7..17.5] Z[0.7..12.5]` | `STL` |
| `-X` | `X = -9.50` mm | `573.3` mm² | `X[-9.5..-9.5] Y[-40.5..17.5] Z[0.0..14.8]` | `STL` |
| `-X` | `X = 8.80` mm | `439.2` mm² | `X[8.8..8.8] Y[-39.7..17.5] Z[0.7..12.5]` | `STL` |
| `+Y` | `Y = 17.50` mm | `46.6` mm² | `X[-9.5..9.5] Y[17.5..17.5] Z[0.0..14.8]` | `STL` |
| `+Y` | `Y = -0.50` mm | `40.9` mm² | `X[-13.6..13.6] Y[-0.5..-0.5] Z[0.0..5.0]` | `STL` |
| `-Y` | `Y = -7.50` mm | `40.9` mm² | `X[-13.6..13.6] Y[-7.5..-7.5] Z[0.0..5.0]` | `STL` |
| `+Z` | `Z = 0.70` mm | `810.4` mm² | `X[-8.8..8.8] Y[-28.5..17.5] Z[0.7..0.7]` | `STL` |
| `+Z` | `Z = 9.80` mm | `715.6` mm² | `X[-9.5..9.5] Y[-35.2..2.5] Z[9.8..9.8]` | `STL` |
| `+Z` | `Z = 14.80` mm | `190.0` mm² | `X[-9.5..9.5] Y[7.5..17.5] Z[14.8..14.8]` | `STL` |
| `-Z` | `Z = -0.00` mm | `1067.0` mm² | `X[-17.0..17.0] Y[-35.0..17.5] Z[0.0..0.0]` | `STL` |
| `-Z` | `Z = 9.10` mm | `614.4` mm² | `X[-8.0..8.0] Y[-35.6..2.8] Z[9.1..9.1]` | `STL` |
| `-Z` | `Z = 14.10` mm | `155.4` mm² | `X[-8.0..8.0] Y[7.8..17.5] Z[14.1..14.1]` | `STL` |

### 5.4 Major Angled Planar Faces (Chamfers, Gussets & Ramps)

| Center (X, Y, Z mm) | Unit Normal | Angle from Z | Area | Source |
|---|---|---|---|---|
| `0.00, -37.76, 5.90` | `[0.0, -0.906, -0.423]` | `65.0°` | `247.4` mm² | `STL` |
| `0.00, 5.00, 12.30` | `[0.0, -0.707, 0.707]` | `45.0°` | `134.4` mm² | `STL` |
| `0.00, 5.21, 11.52` | `[0.0, 0.707, -0.707]` | `45.0°` | `124.6` mm² | `STL` |
| `0.00, -38.49, 9.14` | `[0.0, 0.906, 0.423]` | `65.0°` | `103.4` mm² | `STL` |
| `-8.40, -16.62, 8.31` | `[0.894, 0.0, -0.447]` | `63.4°` | `66.6` mm² | `STL` |
| `8.40, -16.62, 8.31` | `[-0.894, 0.0, -0.447]` | `63.4°` | `66.6` mm² | `STL` |
| `0.00, -36.22, 10.40` | `[0.0, -0.906, -0.423]` | `65.0°` | `53.8` mm² | `STL` |
| `0.00, -35.63, 10.80` | `[0.0, 0.906, 0.423]` | `65.0°` | `41.9` mm² | `STL` |

## 6. Reference Photos

- [`references/photos/tech2c_original/X_carriage_front.jpg`](../../references/photos/tech2c_original/X_carriage_front.jpg)
- [`references/photos/tech2c_original/X_carriage_side.jpg`](../../references/photos/tech2c_original/X_carriage_side.jpg)

## 7. Suggested SolidCraft Modelling Order & Editable Parameters

### Modelling Order
1. Lofted/swept thin-wall nozzle duct (`34.0 × 58.01 × 14.80 mm`) connecting rectangular blower intake to angled nozzle outlet + `2× M3` mounting ears.

### Recommended Editable Parameters (for Parametric Rebuild / Web Configurator)
- `wall_t` (`~1.2–1.6 mm`)
- `nozzle_tip_clearance` (`~2–3 mm`)

## 8. Critical Fits, Print Orientation & Open Questions

- **Critical fits:** Verify clearance to heater block & silicone sock (print in PETG/ABS/ASA, not PLA!).
- **Print orientation:** Intake flange flat on bed.
- **Open questions:**
- Check why orthogonal slices detected internal duct cross-sections as `holes=15` — use the 4-view drawing & Section A–A to inspect internal air channel shape.

## 9. Acceptance Checks (Target Rebuild vs. Source STL)

| Check | Target Value | Allowed Tolerance |
|---|---|---|
| Bounding box (`ΔX × ΔY × ΔZ`) | `34.00 × 58.01 × 14.80 mm` | `±0.05 mm` per axis |
| Volume | `2,943.7 mm³` | `±1.0%` (`2,914.3..2,973.1 mm³`) |
| Primary holes / bores | `Z` (-13.50, -4.00) Ø3.00, `Z` (13.50, -4.00) Ø3.00 | Center `±0.05 mm`, Ø `±0.05 mm` |
| Max surface deviation vs. STL | `original/tech2c/stl/Fan_Duct_v1.2.stl` | **`≤ 0.10 mm`** (95th pct `≤ 0.05 mm`; excl. intentional bug-fixes like non-manifold repair) |
| Watertightness | Single closed solid | `closed = true`, `0` non-manifold edges |

*Self-test note:* Primary envelope, plane heights, bore diameters, centers, and cross-section profile are fully specified across Sections 3–5 and both embedded images. Minor decorative corner radii `< 1.5 mm` not flagged in §5.2 should be matched visually against the Top/Front/Side drawings (`images/Fan_Duct_v1.2_drawing.png`) and verified by the `≤ 0.10 mm` surface-deviation check.
