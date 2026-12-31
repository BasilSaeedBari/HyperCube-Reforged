# Z-007 — `Z_EndStop_v1.2` Design Spec

> **Status / Qty:** `0 (legacy superseded by `Z_Endstop_Holder_APPROX.sc`, mesh-only)` | **Source STL:** `original/tech2c/stl/Z_EndStop_v1.2.stl` | **Existing `.sc` counterpart:** `*(none — mesh-only)*` | **Tag baseline:** `STL` (measured by `Vernier` via `trimesh`)

---

## 1. Purpose, Location & Mating Hardware

- **Purpose:** Clamps a mechanical PCB endstop switch onto a `12 mm` Z smooth rod (`12.00 mm` bore).
- **Location in printer:** Tech2C original Z smooth rod endstop switch mount.
- **Mating parts & hardware:**
- `Z rod` (`Ø12 mm`)
- Mechanical endstop switch (`2× M3` holes)
- **Inferred / unconfirmed details:** User's printer uses `Z_Endstop_Holder_APPROX.sc` (parametric remodel of `enstopmicroswitch12mm.scad`).

## 2. Source Metadata & Coordinate Frame

| Field | Value | Source |
|---|---|---|
| Source file | `original/tech2c/stl/Z_EndStop_v1.2.stl` | `STL` |
| SHA-256 | `2afd4065159d70fa9a134d17d26c2bcd5268aee142fc34fd4cc677bba61281d3` | `STL` |
| Licence | unknown — verify upstream Tech2C (Thingiverse 1752766) | `DIM` |
| Units | `mm` (verified vs. standard fasteners / rods / 2020) | `STD`/`STL` |
| Origin | `[0, 0, 0]` = native STL coordinate origin (bbox min `[-35.00, -8.00, 0.00]` mm) | `STL` |
| Axes | Right-handed (`+X`, `+Y`, `+Z` as stored in STL; print bed rests at `Z = 0.00 mm`) | `STL` |
| Converted-mesh `.sc` | `*(none — mesh-only)*` (`0` user parameters if converted mesh) | `CAD` |

## 3. Global Mesh Properties

| Property | Measured Value | Source |
|---|---|---|
| Bounding box min (`X, Y, Z`) | `[-35.00, -8.00, 0.00] mm` | `STL` |
| Bounding box max (`X, Y, Z`) | `[5.00, 8.00, 21.90] mm` | `STL` |
| Extents (`ΔX × ΔY × ΔZ`) | **`40.00 × 16.00 × 21.90 mm`** | `STL` |
| Volume | **`4,549.2 mm³`** (`4.55 cm³`) | `STL` |
| Surface area | `3,181.7 mm²` | `STL` |
| Center of mass | `[-11.49, -1.21, 6.13] mm` | `STL` |
| Triangles / vertices | `3,700` tris / `1,844` verts | `STL` |
| Shells / Euler | `1` shell(s) / Euler `-6` | `STL` |
| Watertight / non-manifold edges | **`True`** / `0` non-manifold edges | `STL` |

## 4. Dimensioned Drawings & Isometric Views

![Dimensioned Top, Front, Side and Section A-A drawing of Z_EndStop_v1.2](images/Z_EndStop_v1.2_drawing.png)

![Solid shaded dual-angle isometric views of Z_EndStop_v1.2](images/Z_EndStop_v1.2_iso.png)

## 5. Measured Features (Every Detected Loop, Cradle, Wall & Chamfer)

### 5.1 Holes, Hex Nut Traps & Slots / Pockets (Dense Orthogonal Slicing)

| ID | Type | Axis | Center (mm) | Measured Size | Depth & Span (mm) | Thru/Blind | Likely Design Intent (Tag) | Source |
|---|---|---|---|---|---|---|---|---|
| `F1` | Circular hole/bore | `X` | Y=`-3.00`, Z=`19.50` | Ø`3.00` mm | `2.50` (`-9.99..-7.49`) | Blind / internal | M3 self-tap / snug clearance (`EST`) | `STL` |
| `F2` | Circular hole/bore | `Z` | X=`-33.00`, Y=`6.00` | Ø`3.00` mm | `4.79` (`0.23..5.02`) | Blind / internal | M3 self-tap / snug clearance (`EST`) | `STL` |
| `F3` | Slot / pocket / inner loop | `Z` | X=`-23.50`, Y=`0.00` | `15.04 × 4.04` mm | `1.99` (`0.00..1.99`) | Blind / internal | M4 clearance (4.3–4.5 mm) (`STD`) | `STL` |
| `F4` | Circular hole/bore | `Z` | X=`-14.00`, Y=`6.00` | Ø`3.00` mm | `4.79` (`0.23..5.02`) | Blind / internal | M3 self-tap / snug clearance (`EST`) | `STL` |
| `F5` | Slot / pocket / inner loop | `Z` | X=`-8.00`, Y=`0.00` | `5.04 × 12.04` mm | `1.99` (`0.00..1.99`) | Blind / internal | M5 clearance (5.3–5.5 mm) (`STD`) | `STL` |

### 5.2 Partial Cylindrical Cradles, Rod Seats & Large Fillets

| ID | Surface | Axis | Center (mm) | Measured Ø (R) | Axial Span (mm) | Coverage | Fit RMSE | Source |
|---|---|---|---|---|---|---|---|---|
| `C1` | Concave cradle/bore | `Y` | X=`-6.00`, Z=`11.00` | Ø`12.00` (`R=6.00`) | `10.00` (`-8.00..2.00`) | `80.5°` | `0.000` | `STL` |
| `C2` | Concave cradle/bore | `Y` | X=`-6.00`, Z=`11.00` | Ø`12.00` (`R=6.00`) | `10.00` (`-8.00..2.00`) | `80.4°` | `0.000` | `STL` |
| `C3` | Concave cradle/bore | `Y` | X=`-6.00`, Z=`11.00` | Ø`12.00` (`R=6.00`) | `10.00` (`-8.00..2.00`) | `71.9°` | `0.000` | `STL` |
| `C4` | Concave cradle/bore | `Y` | X=`-6.00`, Z=`11.00` | Ø`12.00` (`R=6.00`) | `10.00` (`-8.00..2.00`) | `70.8°` | `0.000` | `STL` |

### 5.3 Major Axis-Aligned Planar Faces (Walls, Flanges & Steps)

| Facing | Plane Coordinate | Area | Bounding Span (mm) | Source |
|---|---|---|---|---|
| `+X` | `X = 5.00` mm | `127.4` mm² | `X[5.0..5.0] Y[-8.0..5.2] Z[0.2..11.5]` | `STL` |
| `+X` | `X = -7.50` mm | `43.8` mm² | `X[-7.5..-7.5] Y[-8.0..2.0] Z[16.8..21.9]` | `STL` |
| `+X` | `X = -2.00` mm | `23.1` mm² | `X[-2.0..-2.0] Y[-5.9..-0.1] Z[16.0..21.2]` | `STL` |
| `-X` | `X = -17.00` mm | `64.9` mm² | `X[-17.0..-17.0] Y[-8.0..2.0] Z[5.0..11.5]` | `STL` |
| `-X` | `X = -35.00` mm | `62.4` mm² | `X[-35.0..-35.0] Y[-5.2..8.0] Z[0.2..5.0]` | `STL` |
| `-X` | `X = -4.50` mm | `43.8` mm² | `X[-4.5..-4.5] Y[-8.0..2.0] Z[16.8..21.9]` | `STL` |
| `+Y` | `Y = 2.00` mm | `193.9` mm² | `X[-17.0..5.0] Y[2.0..2.0] Z[5.0..21.9]` | `STL` |
| `+Y` | `Y = 8.00` mm | `176.4` mm² | `X[-35.0..2.1] Y[8.0..8.0] Z[0.2..5.0]` | `STL` |
| `+Y` | `Y = -5.88` mm | `37.9` mm² | `X[-15.8..3.8] Y[-5.9..-5.9] Z[16.0..21.2]` | `STL` |
| `-Y` | `Y = -8.00` mm | `370.4` mm² | `X[-32.1..5.0] Y[-8.0..-8.0] Z[0.2..21.9]` | `STL` |
| `-Y` | `Y = -0.12` mm | `37.9` mm² | `X[-15.8..3.8] Y[-0.1..-0.1] Z[16.0..21.2]` | `STL` |
| `-Y` | `Y = 2.00` mm | `26.2` mm² | `X[-31.0..-16.0] Y[2.0..2.0] Z[0.2..2.0]` | `STL` |
| `+Z` | `Z = 5.00` mm | `406.9` mm² | `X[-35.0..5.0] Y[-8.0..8.0] Z[5.0..5.0]` | `STL` |
| `+Z` | `Z = 16.00` mm | `66.7` mm² | `X[-15.8..3.8] Y[-5.9..-0.1] Z[16.0..16.0]` | `STL` |
| `-Z` | `Z = -0.00` mm | `451.3` mm² | `X[-34.8..4.8] Y[-7.8..7.8] Z[0.0..0.0]` | `STL` |
| `-Z` | `Z = 2.00` mm | `120.0` mm² | `X[-31.0..-5.5] Y[-6.0..6.0] Z[2.0..2.0]` | `STL` |

### 5.4 Major Angled Planar Faces (Chamfers, Gussets & Ramps)

| Center (X, Y, Z mm) | Unit Normal | Angle from Z | Area | Source |
|---|---|---|---|---|
| — | *(No large flat angled chamfers/gussets ≥ 18 mm²)* | — | — | `STL` |

## 6. Reference Photos

- [`references/photos/tech2c_original/Z_endstop.jpg`](../../references/photos/tech2c_original/Z_endstop.jpg)

## 7. Suggested SolidCraft Modelling Order & Editable Parameters

### Modelling Order
1. Split `Ø12.0 mm` rod collar (`40.0 × 16.0 × 21.9 mm`) with extended switch tab + `2× M3` holes.

### Recommended Editable Parameters (for Parametric Rebuild / Web Configurator)
- `z_rod_d` (`12.0 mm`)
- `switch_hole_pitch`

## 8. Critical Fits, Print Orientation & Open Questions

- **Critical fits:** Superseded by `Z_Endstop_Holder_APPROX.sc`.
- **Print orientation:** Flat on bed.
- **Open questions:**
- Low priority — `Z_Endstop_Holder_APPROX.sc` already models the user's installed part parametrically.

## 9. Acceptance Checks (Target Rebuild vs. Source STL)

| Check | Target Value | Allowed Tolerance |
|---|---|---|
| Bounding box (`ΔX × ΔY × ΔZ`) | `40.00 × 16.00 × 21.90 mm` | `±0.05 mm` per axis |
| Volume | `4,549.2 mm³` | `±1.0%` (`4,503.7..4,594.7 mm³`) |
| Primary holes / bores | `X` (-3.00, 19.50) Ø3.00, `Z` (-33.00, 6.00) Ø3.00, `Z` (-14.00, 6.00) Ø3.00 | Center `±0.05 mm`, Ø `±0.05 mm` |
| Max surface deviation vs. STL | `original/tech2c/stl/Z_EndStop_v1.2.stl` | **`≤ 0.10 mm`** (95th pct `≤ 0.05 mm`; excl. intentional bug-fixes like non-manifold repair) |
| Watertightness | Single closed solid | `closed = true`, `0` non-manifold edges |

*Self-test note:* Primary envelope, plane heights, bore diameters, centers, and cross-section profile are fully specified across Sections 3–5 and both embedded images. Minor decorative corner radii `< 1.5 mm` not flagged in §5.2 should be matched visually against the Top/Front/Side drawings (`images/Z_EndStop_v1.2_drawing.png`) and verified by the `≤ 0.10 mm` surface-deviation check.
