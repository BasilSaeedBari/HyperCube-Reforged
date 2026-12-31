# XY-008-ALT — `EndStopNano_8mm` Design Spec

> **Status / Qty:** `2 (active — X & Y endstops)` | **Source STL:** `original/community/EndStopNano_8mm.stl` | **Existing `.sc` counterpart:** `cad/as_built/printed_parts/EndStopNano_8mm.sc` | **Tag baseline:** `STL` (measured by `Vernier` via `trimesh`)

> [!NOTE]
> **Open C-jaw snap clip:** Orthogonal loop slicing reports `0` closed holes because the `Ø8 mm` rod clip opens at the front (`0.90 × rod_d`). This part matches `original/community/enstopmicroswitch12mm.scad` at `rod_d = 8 mm` (already modeled parametrically as `Z_Endstop_Holder_APPROX.sc` for `12 mm`).

---

## 1. Purpose, Location & Mating Hardware

- **Purpose:** Snap-on holder for a subminiature lever microswitch (`12.8 × 5.8 × 6.5 mm`). **Notice:** This is the **8 mm** version of the exact same design as `original/community/enstopmicroswitch12mm.scad` (already modeled parametrically as `cad/as_built/printed_parts/Z_Endstop_Holder_APPROX.sc`!).
- **Location in printer:** Clipped onto the `8 mm` X rod (`X_EndStop_Nano` at `y_rod_x_l + 47 mm`) and `8 mm` Y rod (`Y_EndStop_Nano`).
- **Mating parts & hardware:**
- `X/Y smooth rod` (`Ø8 mm` C-jaw snap clip)
- `Subminiature microswitch` (`12.8×5.8×6.5 mm`)
- **Inferred / unconfirmed details:** Confirmed white endstop clip in `9.29.15 PM.jpeg` & `9.29.20 PM.jpeg`.

## 2. Source Metadata & Coordinate Frame

| Field | Value | Source |
|---|---|---|
| Source file | `original/community/EndStopNano_8mm.stl` | `STL` |
| SHA-256 | `6ead307051bcff1a959511b6b2dc44cfb74f57c99694bb017f3478ffeb13a8db` | `STL` |
| Licence | unknown — verify upstream source | `DIM` |
| Units | `mm` (verified vs. standard fasteners / rods / 2020) | `STD`/`STL` |
| Origin | `[0, 0, 0]` = native STL coordinate origin (bbox min `[-9.00, -3.50, -7.00]` mm) | `STL` |
| Axes | Right-handed (`+X`, `+Y`, `+Z` as stored in STL; print bed rests at `Z = -7.00 mm`) | `STL` |
| Converted-mesh `.sc` | `cad/as_built/printed_parts/EndStopNano_8mm.sc` (`0` user parameters if converted mesh) | `CAD` |

## 3. Global Mesh Properties

| Property | Measured Value | Source |
|---|---|---|
| Bounding box min (`X, Y, Z`) | `[-9.00, -3.50, -7.00] mm` | `STL` |
| Bounding box max (`X, Y, Z`) | `[9.00, 14.00, 7.00] mm` | `STL` |
| Extents (`ΔX × ΔY × ΔZ`) | **`18.00 × 17.50 × 14.00 mm`** | `STL` |
| Volume | **`2,415.0 mm³`** (`2.42 cm³`) | `STL` |
| Surface area | `1,929.3 mm²` | `STL` |
| Center of mass | `[-0.00, 4.88, -0.04] mm` | `STL` |
| Triangles / vertices | `2,160` tris / `1,082` verts | `STL` |
| Shells / Euler | `1` shell(s) / Euler `2` | `STL` |
| Watertight / non-manifold edges | **`True`** / `0` non-manifold edges | `STL` |

## 4. Dimensioned Drawings & Isometric Views

![Dimensioned Top, Front, Side and Section A-A drawing of EndStopNano_8mm](images/EndStopNano_8mm_drawing.png)

![Solid shaded dual-angle isometric views of EndStopNano_8mm](images/EndStopNano_8mm_iso.png)

## 5. Measured Features (Every Detected Loop, Cradle, Wall & Chamfer)

### 5.1 Holes, Hex Nut Traps & Slots / Pockets (Dense Orthogonal Slicing)

| ID | Type | Axis | Center (mm) | Measured Size | Depth & Span (mm) | Thru/Blind | Likely Design Intent (Tag) | Source |
|---|---|---|---|---|---|---|---|---|
| — | *(No closed inner slice loops detected — check partial cradles / open C-jaws / tilted axes below and in drawing)* | — | — | — | — | — | — | `STL` |

### 5.2 Partial Cylindrical Cradles, Rod Seats & Large Fillets

| ID | Surface | Axis | Center (mm) | Measured Ø (R) | Axial Span (mm) | Coverage | Fit RMSE | Source |
|---|---|---|---|---|---|---|---|---|
| `C1` | Concave cradle/bore | `Z` | X=`0.00`, Y=`-0.00` | Ø`8.10` (`R=4.05`) | `14.00` (`-7.00..7.00`) | `78.8°` | `0.000` | `STL` |
| `C2` | Concave cradle/bore | `Z` | X=`-0.00`, Y=`-0.00` | Ø`8.10` (`R=4.05`) | `14.00` (`-7.00..7.00`) | `78.8°` | `0.000` | `STL` |

### 5.3 Major Axis-Aligned Planar Faces (Walls, Flanges & Steps)

| Facing | Plane Coordinate | Area | Bounding Span (mm) | Source |
|---|---|---|---|---|
| `+X` | `X = 9.00` mm | `171.3` mm² | `X[9.0..9.0] Y[-0.7..11.6] Z[-7.0..7.0]` | `STL` |
| `+X` | `X = -6.60` mm | `37.2` mm² | `X[-6.6..-6.6] Y[5.5..11.8] Z[1.0..7.0]` | `STL` |
| `+X` | `X = -5.50` mm | `24.0` mm² | `X[-5.5..-5.5] Y[5.5..14.0] Z[-7.0..1.0]` | `STL` |
| `-X` | `X = -9.00` mm | `171.3` mm² | `X[-9.0..-9.0] Y[-0.7..11.6] Z[-7.0..7.0]` | `STL` |
| `-X` | `X = 6.60` mm | `37.2` mm² | `X[6.6..6.6] Y[5.5..11.8] Z[1.0..7.0]` | `STL` |
| `-X` | `X = 5.50` mm | `24.0` mm² | `X[5.5..5.5] Y[5.5..14.0] Z[-7.0..1.0]` | `STL` |
| `+Y` | `Y = 5.55` mm | `134.2` mm² | `X[-6.6..6.6] Y[5.5..5.5] Z[-4.0..7.0]` | `STL` |
| `+Y` | `Y = 14.00` mm | `123.4` mm² | `X[-6.6..6.6] Y[14.0..14.0] Z[-7.0..7.0]` | `STL` |
| `+Y` | `Y = 6.55` mm | `18.0` mm² | `X[-4.5..4.5] Y[6.5..6.5] Z[-7.0..-5.0]` | `STL` |
| `-Y` | `Y = 11.75` mm | `110.5` mm² | `X[-6.6..6.6] Y[11.8..11.8] Z[-6.0..7.0]` | `STL` |
| `-Y` | `Y = -3.50` mm | `78.9` mm² | `X[-6.2..6.2] Y[-3.5..-3.5] Z[-7.0..7.0]` | `STL` |
| `+Z` | `Z = 7.00` mm | `164.9` mm² | `X[-9.0..9.0] Y[-3.5..14.0] Z[7.0..7.0]` | `STL` |
| `+Z` | `Z = 1.00` mm | `9.7` mm² | `X[-6.6..6.6] Y[5.5..11.8] Z[1.0..1.0]` | `STL` |
| `-Z` | `Z = -7.00` mm | `174.2` mm² | `X[-9.0..9.0] Y[-3.5..14.0] Z[-7.0..-7.0]` | `STL` |

### 5.4 Major Angled Planar Faces (Chamfers, Gussets & Ramps)

| Center (X, Y, Z mm) | Unit Normal | Angle from Z | Area | Source |
|---|---|---|---|---|
| — | *(No large flat angled chamfers/gussets ≥ 18 mm²)* | — | — | `STL` |

## 6. Reference Photos

- [`references/photos/my_printer/WhatsApp Image 2026-12-29 at 9.29.15 PM.jpeg`](../../references/photos/my_printer/WhatsApp%20Image%202026-12-29%20at%209.29.15%20PM.jpeg)
- [`references/photos/my_printer/WhatsApp Image 2026-12-29 at 9.29.20 PM.jpeg`](../../references/photos/my_printer/WhatsApp%20Image%202026-12-29%20at%209.29.20%20PM.jpeg)

## 7. Suggested SolidCraft Modelling Order & Editable Parameters

### Modelling Order
1. Reuse parametric `Z_Endstop_Holder_APPROX.sc` / `enstopmicroswitch12mm.scad` with **`rod_d = 8 mm`**!

### Recommended Editable Parameters (for Parametric Rebuild / Web Configurator)
- `rod_d` (`8.0 mm` vs `12.0 mm`)
- `rod_clearance` (`0.10–0.20 mm`)
- `switch_w/d/h` (`13.2 × 6.2 × 6.0 mm`)

## 8. Critical Fits, Print Orientation & Open Questions

- **Critical fits:** Open C-jaw clip (`0.90 × rod_d = 7.2 mm` jaw gap on `8 mm` rod) is why orthogonal slice detection reported `0` closed holes.
- **Print orientation:** Upright along `Z` (`14.0 mm` tall); no supports.
- **Open questions:**
- Verify upstream source/license for `EndStopNano_8mm.stl` / `enstopmicroswitch12mm.scad`.
- Consolidate into one parametric `Rod_Endstop_Holder.sc` (`rod_d = 8 / 10 / 12 mm`).

## 9. Acceptance Checks (Target Rebuild vs. Source STL)

| Check | Target Value | Allowed Tolerance |
|---|---|---|
| Bounding box (`ΔX × ΔY × ΔZ`) | `18.00 × 17.50 × 14.00 mm` | `±0.05 mm` per axis |
| Volume | `2,415.0 mm³` | `±1.0%` (`2,390.8..2,439.2 mm³`) |
| Primary holes / bores | Verify primary functional bores/cradles visually against Section A–A | Center `±0.05 mm`, Ø `±0.05 mm` |
| Max surface deviation vs. STL | `original/community/EndStopNano_8mm.stl` | **`≤ 0.10 mm`** (95th pct `≤ 0.05 mm`; excl. intentional bug-fixes like non-manifold repair) |
| Watertightness | Single closed solid | `closed = true`, `0` non-manifold edges |

*Self-test note:* Primary envelope, plane heights, bore diameters, centers, and cross-section profile are fully specified across Sections 3–5 and both embedded images. Minor decorative corner radii `< 1.5 mm` not flagged in §5.2 should be matched visually against the Top/Front/Side drawings (`images/EndStopNano_8mm_drawing.png`) and verified by the `≤ 0.10 mm` surface-deviation check.
