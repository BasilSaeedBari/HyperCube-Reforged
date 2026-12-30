# HyperCube 3D Printer Redesign — CAD Documentation

Reverse-engineered mechanical documentation for the redesigned **HyperCube** CoreXY 3D printer, generated from `Original/` STLs, `CAD/` STEP/SolidCraft hardware models, the root `HyperCube_Z_Carriage_Printed_Bushing.{sc,step,stl}` redesign, and 83 reference/build images.

> [!IMPORTANT]
> **Read-only source preservation.** No source file was modified. Every deliverable lives inside `Documentation/`.

> [!NOTE]
> **Updated with user-supplied HyperCube BOM (`X200 × Y200 × Z155`, links omitted).** Extrusion cut lengths (`340 / 303 / 350 / 285 / 135 mm`), smooth rod lengths (`8×300`, `10×360`, `12×400 mm`), leadscrew (`T8×300`, 8 mm lead), electronics (`RAMPS 1.4/1.6 + Mega`, `A4988`, `LCD2004`, `12V 30A 360W PSU`, `MK3 heatbed`), fastener packs, and print settings are now tagged `DIM` in [`BOM.csv`](BOM.csv), [`assembly.yaml`](assembly.yaml), and [`Assembly.md`](Assembly.md). Remaining physical-build mismatches and missing STLs are tracked in [`OpenQuestions.md`](OpenQuestions.md).

---

## Coordinate System & Datum

Right-handed global coordinate system (millimetres):

- **Origin `[0, 0, 0]`:** Outer bottom front-left corner of the 2020 aluminum frame.
- **`+X`:** Right (along X carriage travel).
- **`+Y`:** Toward the rear (where the Z smooth rods, Z leadscrew, and XY idlers live).
- **`+Z`:** Up (bed moves down as Z increases? Check firmware; axis points up).

```text
          +Z (up)
           |   +Y (back — Z rods, leadscrew, XY idlers)
           |  /
           | /
  [0,0,0]--+--------> +X (right)
  (front-left bottom outer corner)
```

![Reference assembly views](renders/assembly_views.png)

---

## Source & Uncertainty Tags

| Tag | Meaning |
| --- | --- |
| `CAD` | Read directly from `.step`/`.stp` or SolidCraft `.sc` (`document.json`) |
| `STL` | Measured programmatically from STL mesh geometry (`trimesh` / `numpy` / `scipy`) |
| `DIM` | Read from a value written in `Original/Configuration.h` or drawing |
| `STD` | Taken from a standard part specification (named inline) |
| `EST` | Estimated from photos or Tech2C reference HyperCube BOM (with ± range) |
| `UNKNOWN` | Cannot be determined from provided files |

---

## How to Use These Files

| Deliverable | Purpose |
| --- | --- |
| [`Assembly.md`](Assembly.md) | Subassemblies in build order, key alignment stack-ups, belt planes, and screw totals |
| [`assembly.yaml`](assembly.yaml) | Machine-readable poses, local origins, measured hole features, connections, and CAD sources |
| [`BOM.csv`](BOM.csv) | Reconciled bill of materials (printed parts, frame, motion, electronics, active fastener totals) |
| [`Parts/`](Parts/) | One Markdown datasheet per unique part (`XY-001.md` … `HE-008.md`), with ortho/iso renders |
| [`OpenQuestions.md`](OpenQuestions.md) | Every `UNKNOWN`, `EST`, missing STL, and specification conflict with exact measurements needed |
| [`Verification.md`](Verification.md) | Automated checks run, pass/warn/fail results, and confidence rating per subassembly |
| [`scripts/`](scripts/) | Reproducible Python scripts used to measure, inspect CAD, assemble, verify, and generate docs |
