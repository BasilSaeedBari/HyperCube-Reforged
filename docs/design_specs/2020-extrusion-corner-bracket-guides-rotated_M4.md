# FRM-BRK-BED — `2020-extrusion-corner-bracket-guides-rotated_M4` Design Spec

> **Status / Qty:** `4 (active in assembly; 2 visible in ref photo; converted & de-rotated as `Bed_Corner_Bracket_M4.sc`)` | **Source STL:** `original/community/2020-extrusion-corner-bracket-guides-rotated_M4.stl` | **Existing `.sc` counterpart:** `cad/as_built/printed_parts/Bed_Corner_Bracket_M4.sc` | **Tag baseline:** `STL` (measured by `Vernier` via `trimesh`)

> [!IMPORTANT]
> **Rotated STL orientation:** Raw STL is tilted **45° in XZ** (`Z = 41.45..58.06 mm`) for printing. The orthogonal X/Y/Z slice detector reports angled M4 holes as elliptical loops — read the actual circular M4 hole positions from the de-rotated `cad/as_built/printed_parts/Bed_Corner_Bracket_M4.sc` (`20.00 × 20.00 × 18.00 mm`) and the drawings below.

---

## 1. Purpose, Location & Mating Hardware

- **Purpose:** Standard 90° L-shaped internal corner gusset with T-slot alignment tabs for M4 bolts. **Important orientation note:** The raw STL is **rotated 45° in the XZ plane** (`25.46 × 18.00 × 16.61 mm`, `Z = 41.45..58.06 mm`) for support-free printing — so the cylindrical M4 holes appear elliptical in orthogonal slices! `cad/as_built/printed_parts/Bed_Corner_Bracket_M4.sc` is the de-rotated upright version (`20.00 × 20.00 × 18.00 mm`).
- **Location in printer:** Inner corners of the 2020 bed carriage frame (`2× 285 mm` side arms + `1× 135 mm` cross-rail).
- **Mating parts & hardware:**
- `BED-RAILS` (`2× M4` + T-nuts)
- **Inferred / unconfirmed details:** White bed-frame corner bracket visible in `9.29.16 PM (2).jpeg`. Reference STL uploaded by user.

## 2. Source Metadata & Coordinate Frame

| Field | Value | Source |
|---|---|---|
| Source file | `original/community/2020-extrusion-corner-bracket-guides-rotated_M4.stl` | `STL` |
| SHA-256 | `2417f186dcc0ad9f2cfe25a4a51211e331d21d6709a70e2b93c80695cadcc47b` | `STL` |
| Licence | unknown — verify upstream source | `DIM` |
| Units | `mm` (verified vs. standard fasteners / rods / 2020) | `STD`/`STL` |
| Origin | `[0, 0, 0]` = native STL coordinate origin (bbox min `[-20.72, -14.00, 41.44]` mm) | `STL` |
| Axes | Right-handed (`+X`, `+Y`, `+Z` as stored in STL; print bed rests at `Z = 41.44 mm`) | `STL` |
| Converted-mesh `.sc` | `cad/as_built/printed_parts/Bed_Corner_Bracket_M4.sc` (`0` user parameters if converted mesh) | `CAD` |

## 3. Global Mesh Properties

| Property | Measured Value | Source |
|---|---|---|
| Bounding box min (`X, Y, Z`) | `[-20.72, -14.00, 41.44] mm` | `STL` |
| Bounding box max (`X, Y, Z`) | `[4.74, 4.00, 58.05] mm` | `STL` |
| Extents (`ΔX × ΔY × ΔZ`) | **`25.46 × 18.00 × 16.61 mm`** | `STL` |
| Volume | **`2,760.6 mm³`** (`2.76 cm³`) | `STL` |
| Surface area | `1,954.2 mm²` | `STL` |
| Center of mass | `[-7.99, -5.00, 47.41] mm` | `STL` |
| Triangles / vertices | `402` tris / `199` verts | `STL` |
| Shells / Euler | `1` shell(s) / Euler `-2` | `STL` |
| Watertight / non-manifold edges | **`True`** / `0` non-manifold edges | `STL` |

## 4. Dimensioned Drawings & Isometric Views

![Dimensioned Top, Front, Side and Section A-A drawing of 2020-extrusion-corner-bracket-guides-rotated_M4](images/2020-extrusion-corner-bracket-guides-rotated_M4_drawing.png)

![Solid shaded dual-angle isometric views of 2020-extrusion-corner-bracket-guides-rotated_M4](images/2020-extrusion-corner-bracket-guides-rotated_M4_iso.png)

## 5. Measured Features (Every Detected Loop, Cradle, Wall & Chamfer)

### 5.1 Holes, Hex Nut Traps & Slots / Pockets (Dense Orthogonal Slicing)

| ID | Type | Axis | Center (mm) | Measured Size | Depth & Span (mm) | Thru/Blind | Likely Design Intent (Tag) | Source |
|---|---|---|---|---|---|---|---|---|
| `F1` | Slot / pocket / inner loop | `X` | Y=`-5.00`, Z=`45.95` | `4.39 × 6.21` mm | `0.50` (`-15.95..-15.44`) | Blind / internal | M4 clearance (4.3–4.5 mm) (`STD`) | `STL` |
| `F2` | Slot / pocket / inner loop | `X` | Y=`-4.95`, Z=`45.96` | `4.40 × 6.22` mm | `0.50` (`-0.54..-0.04`) | Blind / internal | M4 clearance (4.3–4.5 mm) (`STD`) | `STL` |
| `F3` | Slot / pocket / inner loop | `Z` | X=`-15.70`, Y=`-5.00` | `6.21 × 4.39` mm | `0.50` (`45.70..46.21`) | Blind / internal | M4 clearance (4.3–4.5 mm) (`STD`) | `STL` |
| `F4` | Slot / pocket / inner loop | `Z` | X=`-7.99`, Y=`-5.00` | `15.39 × 12.01` mm | `0.50` (`42.42..42.92`) | Blind / internal | Ø12 mm smooth rod / probe bore (+clearance) (`STD`) | `STL` |
| `F5` | Slot / pocket / inner loop | `Z` | X=`-0.29`, Y=`-4.95` | `6.22 × 4.40` mm | `0.50` (`45.70..46.21`) | Blind / internal | M4 clearance (4.3–4.5 mm) (`STD`) | `STL` |

### 5.2 Partial Cylindrical Cradles, Rod Seats & Large Fillets

| ID | Surface | Axis | Center (mm) | Measured Ø (R) | Axial Span (mm) | Coverage | Fit RMSE | Source |
|---|---|---|---|---|---|---|---|---|
| — | *(None detected above threshold ≥ 60° concave / ≥ 90° convex)* | — | — | — | — | — | — | `STL` |

### 5.3 Major Axis-Aligned Planar Faces (Walls, Flanges & Steps)

| Facing | Plane Coordinate | Area | Bounding Span (mm) | Source |
|---|---|---|---|---|
| `+Y` | `Y = 4.00` mm | `203.7` mm² | `X[-20.5..4.5] Y[4.0..4.0] Z[41.4..55.9]` | `STL` |
| `+Y` | `Y = -11.00` mm | `78.2` mm² | `X[-16.8..0.8] Y[-11.0..-11.0] Z[41.4..50.3]` | `STL` |
| `+Y` | `Y = -2.65` mm | `39.1` mm² | `X[-20.7..4.7] Y[-2.6..-2.6] Z[43.4..58.0]` | `STL` |
| `-Y` | `Y = -14.00` mm | `203.7` mm² | `X[-20.5..4.5] Y[-14.0..-14.0] Z[41.4..55.9]` | `STL` |
| `-Y` | `Y = 1.00` mm | `78.2` mm² | `X[-16.8..0.8] Y[1.0..1.0] Z[41.4..50.3]` | `STL` |
| `-Y` | `Y = -7.35` mm | `39.1` mm² | `X[-20.7..4.7] Y[-7.3..-7.3] Z[43.4..58.0]` | `STL` |
| `-Z` | `Z = 41.44` mm | `182.3` mm² | `X[-18.9..3.0] Y[-14.0..4.0] Z[41.4..41.4]` | `STL` |

### 5.4 Major Angled Planar Faces (Chamfers, Gussets & Ramps)

| Center (X, Y, Z mm) | Unit Normal | Angle from Z | Area | Source |
|---|---|---|---|---|
| `-14.24, -5.00, 49.68` | `[-0.707, 0.0, 0.707]` | `45.0°` | `235.0` mm² | `STL` |
| `-1.75, -5.00, 49.68` | `[0.707, -0.0, 0.707]` | `45.0°` | `235.0` mm² | `STL` |
| `-12.24, -5.00, 46.03` | `[0.707, 0.0, -0.707]` | `45.0°` | `135.0` mm² | `STL` |
| `-3.75, -5.01, 46.03` | `[-0.707, 0.0, -0.707]` | `45.0°` | `135.0` mm² | `STL` |
| `-1.15, -5.01, 50.50` | `[0.707, -0.0, 0.707]` | `45.0°` | `55.4` mm² | `STL` |
| `-14.84, -5.00, 50.50` | `[-0.707, -0.0, 0.707]` | `45.0°` | `55.4` mm² | `STL` |
| `3.68, -5.00, 42.14` | `[0.707, 0.0, -0.707]` | `45.0°` | `36.1` mm² | `STL` |
| `-19.66, -5.00, 42.14` | `[-0.707, 0.0, -0.707]` | `45.0°` | `36.0` mm² | `STL` |

## 6. Reference Photos

- [`references/photos/my_printer/WhatsApp Image 2026-12-29 at 9.29.16 PM (2).jpeg`](../../references/photos/my_printer/WhatsApp%20Image%202026-12-29%20at%209.29.16%20PM%20%282%29.jpeg)

## 7. Suggested SolidCraft Modelling Order & Editable Parameters

### Modelling Order
1. De-rotate `45°` around Y (or sketch fresh `20 × 20 mm` L-bracket, `18 mm` wide, `~4 mm` flange thickness, angled `45°` side gussets).
2. Add T-slot guide tabs (`~5.8 mm` wide) on both inner rail faces and `2× Ø4.3 mm` M4 clearance holes centered on the legs.

### Recommended Editable Parameters (for Parametric Rebuild / Web Configurator)
- `ext_size` (`20.0 mm`)
- `bracket_w` (`18.0 mm`)
- `bolt_d` (`4.3 mm` M4)

## 8. Critical Fits, Print Orientation & Open Questions

- **Critical fits:** Minor coplanar tangent noise (`0.055 mm³`) vs bed side rail in converted mesh — disappears when remodeled natively!
- **Print orientation:** 45° apex up (exact raw STL orientation!) or side flat on bed.
- **Open questions:**
- Verify exact M4 hole center distance from corner on the de-rotated `.sc` (cross-check against `Bed_Corner_Bracket_M4.sc` when rebuilding).

## 9. Acceptance Checks (Target Rebuild vs. Source STL)

| Check | Target Value | Allowed Tolerance |
|---|---|---|
| Bounding box (`ΔX × ΔY × ΔZ`) | `25.46 × 18.00 × 16.61 mm` | `±0.05 mm` per axis |
| Volume | `2,760.6 mm³` | `±1.0%` (`2,733.0..2,788.2 mm³`) |
| Primary holes / bores | Verify primary functional bores/cradles visually against Section A–A | Center `±0.05 mm`, Ø `±0.05 mm` |
| Max surface deviation vs. STL | `original/community/2020-extrusion-corner-bracket-guides-rotated_M4.stl` | **`≤ 0.10 mm`** (95th pct `≤ 0.05 mm`; excl. intentional bug-fixes like non-manifold repair) |
| Watertightness | Single closed solid | `closed = true`, `0` non-manifold edges |

*Self-test note:* Primary envelope, plane heights, bore diameters, centers, and cross-section profile are fully specified across Sections 3–5 and both embedded images. Minor decorative corner radii `< 1.5 mm` not flagged in §5.2 should be matched visually against the Top/Front/Side drawings (`images/2020-extrusion-corner-bracket-guides-rotated_M4_drawing.png`) and verified by the `≤ 0.10 mm` surface-deviation check.
