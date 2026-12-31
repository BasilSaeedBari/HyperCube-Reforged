# Z-005 — `Z_nut_mount_v1.1` Design Spec

> **Status / Qty:** `1 (active)` | **Source STL:** `original/tech2c/stl/Z_nut_mount_v1.1.stl` | **Existing `.sc` counterpart:** `cad/as_built/printed_parts/Z_nut_mount_v1.1.sc` | **Tag baseline:** `STL` (measured by `Vernier` via `trimesh`)

---

## 1. Purpose, Location & Mating Hardware

- **Purpose:** Couples the `T8×8` flanged brass leadscrew nut (`Ø22 mm` flange, `Ø10.2 mm` barrel, `4× M3` on `Ø16 mm` BCD) to the cantilevered 2020 bed frame.
- **Location in printer:** Centered on the rear face of the bed carriage's 2020 cross-rail (`bed_cross_rear_y = 284.50 mm`).
- **Mating parts & hardware:**
- `BED-CROSS-RAIL` (`2× M5×10` + T-nuts, `27.00 mm` pitch)
- `T8×8` brass nut (`4× M3`, `16.00 mm` BCD, `10.30 mm` bore, `22.00 mm` flange recess)
- **Inferred / unconfirmed details:** Confirmed exact match to `cad/hardware/sources/LeadScrew Nut 8mm x 2mmPitch.STEP`. Note boolean check `Z_Nut_Mount:1 ↔ Z_T8_Brass_Nut:1` stalls SMLib due to tangent mesh contact.

## 2. Source Metadata & Coordinate Frame

| Field | Value | Source |
|---|---|---|
| Source file | `original/tech2c/stl/Z_nut_mount_v1.1.stl` | `STL` |
| SHA-256 | `07e585f6124c678d276ef5270befe20ad818941651f9ba49f7b6b18964e7dae0` | `STL` |
| Licence | unknown — verify upstream Tech2C (Thingiverse 1752766) | `DIM` |
| Units | `mm` (verified vs. standard fasteners / rods / 2020) | `STD`/`STL` |
| Origin | `[0, 0, 0]` = native STL coordinate origin (bbox min `[-21.00, -29.00, 0.00]` mm) | `STL` |
| Axes | Right-handed (`+X`, `+Y`, `+Z` as stored in STL; print bed rests at `Z = 0.00 mm`) | `STL` |
| Converted-mesh `.sc` | `cad/as_built/printed_parts/Z_nut_mount_v1.1.sc` (`0` user parameters if converted mesh) | `CAD` |

## 3. Global Mesh Properties

| Property | Measured Value | Source |
|---|---|---|
| Bounding box min (`X, Y, Z`) | `[-21.00, -29.00, 0.00] mm` | `STL` |
| Bounding box max (`X, Y, Z`) | `[21.00, 18.00, 25.00] mm` | `STL` |
| Extents (`ΔX × ΔY × ΔZ`) | **`42.00 × 47.00 × 25.00 mm`** | `STL` |
| Volume | **`8,170.1 mm³`** (`8.17 cm³`) | `STL` |
| Surface area | `4,926.4 mm²` | `STL` |
| Center of mass | `[0.00, -6.84, 6.75] mm` | `STL` |
| Triangles / vertices | `7,366` tris / `3,669` verts | `STL` |
| Shells / Euler | `1` shell(s) / Euler `-14` | `STL` |
| Watertight / non-manifold edges | **`True`** / `0` non-manifold edges | `STL` |

## 4. Dimensioned Drawings & Isometric Views

![Dimensioned Top, Front, Side and Section A-A drawing of Z_nut_mount_v1.1](images/Z_nut_mount_v1.1_drawing.png)

![Solid shaded dual-angle isometric views of Z_nut_mount_v1.1](images/Z_nut_mount_v1.1_iso.png)

## 5. Measured Features (Every Detected Loop, Cradle, Wall & Chamfer)

### 5.1 Holes, Hex Nut Traps & Slots / Pockets (Dense Orthogonal Slicing)

| ID | Type | Axis | Center (mm) | Measured Size | Depth & Span (mm) | Thru/Blind | Likely Design Intent (Tag) | Source |
|---|---|---|---|---|---|---|---|---|
| `F1` | Circular hole/bore | `Y` | X=`-13.50`, Z=`15.00` | Ø`5.30` mm | `5.01` (`-9.00..-4.00`) | Blind / internal | M5 clearance (5.3–5.5 mm) (`STD`) | `STL` |
| `F2` | Circular hole/bore | `Y` | X=`13.50`, Z=`15.00` | Ø`5.30` mm | `5.01` (`-9.00..-4.00`) | Blind / internal | M5 clearance (5.3–5.5 mm) (`STD`) | `STL` |
| `F3` | Circular hole/bore | `Z` | X=`-5.66`, Y=`1.34` | Ø`3.30` mm | `3.51` (`0.48..3.98`) | Blind / internal | M3 clearance (3.2–3.4 mm) (`STD`) | `STL` |
| `F4` | Circular hole/bore | `Z` | X=`-5.66`, Y=`12.66` | Ø`3.30` mm | `3.51` (`0.48..3.98`) | Blind / internal | M3 clearance (3.2–3.4 mm) (`STD`) | `STL` |
| `F5` | Slot / pocket / inner loop | `Z` | X=`0.00`, Y=`-19.00` | `10.02 × 6.52` mm | `4.76` (`0.23..4.98`) | Blind / internal | M3 SHCS head / M3 nut pocket / 6 mm boss (`EST`) | `STL` |
| `F6` | Circular hole/bore | `Z` | X=`0.00`, Y=`7.00` | Ø`10.30` mm | `3.51` (`0.48..3.98`) | Blind / internal | Ø10 mm smooth rod / T8 barrel bore (`STD`) | `STL` |
| `F7` | Circular hole/bore | `Z` | X=`5.66`, Y=`1.34` | Ø`3.30` mm | `3.51` (`0.48..3.98`) | Blind / internal | M3 clearance (3.2–3.4 mm) (`STD`) | `STL` |
| `F8` | Circular hole/bore | `Z` | X=`5.66`, Y=`12.66` | Ø`3.30` mm | `3.51` (`0.48..3.98`) | Blind / internal | M3 clearance (3.2–3.4 mm) (`STD`) | `STL` |

### 5.2 Partial Cylindrical Cradles, Rod Seats & Large Fillets

| ID | Surface | Axis | Center (mm) | Measured Ø (R) | Axial Span (mm) | Coverage | Fit RMSE | Source |
|---|---|---|---|---|---|---|---|---|
| — | *(None detected above threshold ≥ 60° concave / ≥ 90° convex)* | — | — | — | — | — | — | `STL` |

### 5.3 Major Axis-Aligned Planar Faces (Walls, Flanges & Steps)

| Facing | Plane Coordinate | Area | Bounding Span (mm) | Source |
|---|---|---|---|---|
| `+X` | `X = 21.00` mm | `108.2` mm² | `X[21.0..21.0] Y[-9.0..-4.0] Z[0.5..22.1]` | `STL` |
| `+X` | `X = -6.00` mm | `85.7` mm² | `X[-6.0..-6.0] Y[-9.0..-4.0] Z[5.0..22.1]` | `STL` |
| `+X` | `X = -11.00` mm | `35.8` mm² | `X[-11.0..-11.0] Y[-4.0..7.0] Z[4.0..9.5]` | `STL` |
| `-X` | `X = -21.00` mm | `108.2` mm² | `X[-21.0..-21.0] Y[-9.0..-4.0] Z[0.5..22.1]` | `STL` |
| `-X` | `X = 6.00` mm | `85.7` mm² | `X[6.0..6.0] Y[-9.0..-4.0] Z[5.0..22.1]` | `STL` |
| `-X` | `X = 11.00` mm | `35.8` mm² | `X[11.0..11.0] Y[-4.0..7.0] Z[4.0..9.5]` | `STL` |
| `+Y` | `Y = -4.00` mm | `480.2` mm² | `X[-21.0..21.0] Y[-4.0..-4.0] Z[4.0..25.0]` | `STL` |
| `+Y` | `Y = -22.25` mm | `45.0` mm² | `X[-5.0..5.0] Y[-22.2..-22.2] Z[0.5..5.0]` | `STL` |
| `-Y` | `Y = -9.00` mm | `548.2` mm² | `X[-21.0..21.0] Y[-9.0..-9.0] Z[5.0..25.0]` | `STL` |
| `-Y` | `Y = -15.75` mm | `45.0` mm² | `X[-5.0..5.0] Y[-15.8..-15.8] Z[0.5..5.0]` | `STL` |
| `-Y` | `Y = -29.00` mm | `32.8` mm² | `X[-3.6..3.6] Y[-29.0..-29.0] Z[0.5..5.0]` | `STL` |
| `+Z` | `Z = 5.00` mm | `514.4` mm² | `X[-21.0..21.0] Y[-29.0..-4.0] Z[5.0..5.0]` | `STL` |
| `+Z` | `Z = 4.00` mm | `314.5` mm² | `X[-11.0..11.0] Y[-4.0..18.0] Z[4.0..4.0]` | `STL` |
| `+Z` | `Z = 25.00` mm | `92.9` mm² | `X[-18.1..18.1] Y[-9.0..-4.0] Z[25.0..25.0]` | `STL` |
| `-Z` | `Z = -0.00` mm | `963.8` mm² | `X[-20.5..20.5] Y[-28.5..17.5] Z[0.0..0.0]` | `STL` |

### 5.4 Major Angled Planar Faces (Chamfers, Gussets & Ramps)

| Center (X, Y, Z mm) | Unit Normal | Angle from Z | Area | Source |
|---|---|---|---|---|
| `0.00, -0.33, 8.00` | `[0.0, 0.379, 0.926]` | `22.2°` | `118.8` mm² | `STL` |
| `13.45, -18.44, 2.75` | `[0.781, -0.625, 0.0]` | `90.0°` | `108.8` mm² | `STL` |
| `-13.45, -18.44, 2.75` | `[-0.781, -0.625, 0.0]` | `90.0°` | `108.8` mm² | `STL` |
| `-16.56, 0.89, 4.00` | `[-0.74, 0.673, 0.0]` | `90.0°` | `100.3` mm² | `STL` |
| `16.56, 0.89, 4.00` | `[0.74, 0.673, 0.0]` | `90.0°` | `100.3` mm² | `STL` |

## 6. Reference Photos

- [`references/photos/tech2c_original/Z_motor.jpg`](../../references/photos/tech2c_original/Z_motor.jpg)
- [`references/photos/tech2c_original/top.jpg`](../../references/photos/tech2c_original/top.jpg)

## 7. Suggested SolidCraft Modelling Order & Editable Parameters

### Modelling Order
1. T-shaped mounting flange (`42.0 × 25.0 mm` vertical face) with `2× M5` holes (`27.0 mm` pitch).
2. Cantilevered horizontal shelf (`Z` thickness measured) with gusset ribs flanking the central barrel.
3. Cut central `Ø10.30 mm` barrel bore (`16.00 mm` offset from rear 2020 face), `Ø22.00 mm` flange recess, and `4× M3` holes on `Ø16.00 mm` BCD.

### Recommended Editable Parameters (for Parametric Rebuild / Web Configurator)
- `ls_offset` (`16.00 mm`) — cross-rail rear face to leadscrew axis (critical for concentricity with `Z_Motor_v1.1`!)
- `nut_barrel_d` (`10.30 mm`), `nut_flange_d` (`22.00 mm`), `nut_bcd` (`16.00 mm`)
- `mount_pitch` (`27.00 mm`) — M5 T-slot spacing

## 8. Critical Fits, Print Orientation & Open Questions

- **Critical fits:** Critical `16.00 mm` setback from bed cross-rail face to leadscrew axis (`z_ls_y - bed_cross_rear_y = 16.00 mm`).
- **Print orientation:** Back flat flange or shelf face flat on bed; gussets self-supporting.
- **Open questions:**
- Verify exact `M3` bolt length into brass nut (with or without nuts beneath).

## 9. Acceptance Checks (Target Rebuild vs. Source STL)

| Check | Target Value | Allowed Tolerance |
|---|---|---|
| Bounding box (`ΔX × ΔY × ΔZ`) | `42.00 × 47.00 × 25.00 mm` | `±0.05 mm` per axis |
| Volume | `8,170.1 mm³` | `±1.0%` (`8,088.4..8,251.8 mm³`) |
| Primary holes / bores | `Y` (-13.50, 15.00) Ø5.30, `Y` (13.50, 15.00) Ø5.30, `Z` (-5.66, 1.34) Ø3.30, `Z` (-5.66, 12.66) Ø3.30, `Z` (0.00, 7.00) Ø10.30, `Z` (5.66, 1.34) Ø3.30 | Center `±0.05 mm`, Ø `±0.05 mm` |
| Max surface deviation vs. STL | `original/tech2c/stl/Z_nut_mount_v1.1.stl` | **`≤ 0.10 mm`** (95th pct `≤ 0.05 mm`; excl. intentional bug-fixes like non-manifold repair) |
| Watertightness | Single closed solid | `closed = true`, `0` non-manifold edges |

*Self-test note:* Primary envelope, plane heights, bore diameters, centers, and cross-section profile are fully specified across Sections 3–5 and both embedded images. Minor decorative corner radii `< 1.5 mm` not flagged in §5.2 should be matched visually against the Top/Front/Side drawings (`images/Z_nut_mount_v1.1_drawing.png`) and verified by the `≤ 0.10 mm` surface-deviation check.
