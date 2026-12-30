# HyperCube Reforged

Preserving, documenting, and retrofitting **Tech2C's HyperCube** CoreXY 3D printer in **SolidCraft** — starting with an accurate as-built digital twin, moving to drop-in printed retrofits, and building toward a fully parametric printer and web configurator.

> [!NOTE]
> **Honest status (2026-12-30):** The as-built SolidCraft assembly (`614` bodies) and redesigned Z-bushing configuration (`608` bodies) are complete, verified, and exported to STEP via Git LFS. Only **3 printed/retrofit parts** are truly parametric today; the rest are converted STL meshes or `APPROX` stand-ins. Physical frame/bed measurements flagged `EST`, the **low-cost probe retrofit**, and the **web configurator** are not finished yet.

---

## Current Status

| Area | Status | Details |
|---|---|---|
| **As-built assembly** (`As_Built`) | Working (`EST` dims) | `cad/assembly/HyperCube_AsBuilt.sc` — `614` bodies, `380 × 343 × 350 mm` bare outer 2020 envelope, `8 mm` X & Y rods, `12 mm` Z rods, `T8×8` leadscrew, RAMPS 1.4 + LCD2004 + Mean Well SE-450-12 + MK8 extruder |
| **Z-bushing retrofit** (`Redesigned_Z_Bushing`) | Testing fit | `cad/retrofits/z_bushing/HyperCube_Z_Carriage_Printed_Bushing.sc` — parametric 12-tooth compliant PLA slip bushing (`L = 45 mm`, `bore_d = 12.50 mm` w/ `88.2°` bottom relief taper); `12.52` / `12.55 mm` fit-test rings exported |
| **Low-cost probe retrofit** | Not started | No CAD exists yet (legacy `E3D_sensor_mount_v1.2.stl` is preserved in `original/tech2c/stl/` only) |
| **Full parametric conversion** | Early | 24 printed parts in `cad/as_built/printed_parts/` are converted STL meshes (`0` params); see [`manifest/parts.yaml`](manifest/parts.yaml) |
| **Web configurator** | Not started | Frame parameters (`frame_w`, `frame_d`, `frame_h`) are **outer 2020 dimensions, not build volume** |

For the full list of `APPROX` stand-ins, `EST` measurements needed on the physical printer, known overlaps, and nozzle-reach findings, see [`cad/assembly/README_APPROX_AND_OPEN.md`](cad/assembly/README_APPROX_AND_OPEN.md).

---

## Repository Structure

| Path | Contents |
|---|---|
| [`manifest/parts.yaml`](manifest/parts.yaml) | Machine-readable parts manifest (ID, files, status, licence, geometry type, parameters, interfaces) |
| [`AGENTS.md`](AGENTS.md) | Fast-start instructions, source-of-truth order, and safety rules for AI agents |
| `original/tech2c/` | Read-only upstream Tech2C STLs (`stl/`), firmware reference (`firmware/`), and [`NOTICE.md`](original/tech2c/NOTICE.md) |
| `original/community/` | User-supplied third-party STLs and OpenSCAD source (`enstopmicroswitch12mm.scad`) |
| `cad/assembly/` | Master SolidCraft assembly (`HyperCube_AsBuilt.sc`), Git LFS STEP exports, verification screenshots, and [`README_APPROX_AND_OPEN.md`](cad/assembly/README_APPROX_AND_OPEN.md) |
| `cad/as_built/printed_parts/` | Active as-built `.sc` printed parts (23 converted STLs + parametric `Z_Endstop_Holder_APPROX.sc`) |
| `cad/retrofits/z_bushing/` | Parametric printed compliant-bushing Z carriage, fit-test ring, STEP export, and preview |
| `cad/hardware/vitamins/` | Shared COTS vitamin `.sc` files linked by the assembly (motors, bearings, electronics, fasteners, `APPROX` parts) |
| `cad/hardware/sources/` | Non-duplicate raw vendor STEP/STP/`.sc` models (`mcmaster/` is locally kept and git-ignored) |
| `exports/` | Printable outputs: `stl/z_bushing/`, `stl/fit_test/`, `3mf/`, `gcode/`, and `slicer_profiles/` |
| `docs/` | Engineering docs (`Assembly.md`, `BOM.csv`, `OpenQuestions.md`, `PlayReferenceAnalysis.md`, `Verification.md`, `assembly.yaml`), `parts/` datasheets, `data/` JSONs, `renders/`, and `print_logs/` |
| `references/` | Photos (`my_printer/`, `tech2c_original/`, git-ignored `community_builds/`), MIT compliant-bushing inspiration (`compliant_bushing_mit/`), and git-ignored `printrbot_play/` |
| `scripts/` | Python measurement, kinematics, rendering, and documentation scripts (portable `ROOT` via `__file__`) |
| `archive/` | Preserved historical items (nothing deleted): `agent_context/`, `duplicates/`, `legacy_build123d/`, `legacy_docs/`, `unused_cad/` |

---

## How to Open & Rebuild the CAD

### Requirements
- **SolidCraft `0.76.0`** (GUI or `solidcraft-cli`)
- **`techsquid-extrusions` plugin** (generates all 15 T-slot 2020 extrusions; pass `--keep-plugin-approvals` when running headless via `solidcraft-cli`)
- **Git LFS** (for `*.step` / `*.STEP` / `*.stp` / `*.STP` — run `git lfs pull` after cloning to fetch the two full-assembly STEP exports)

### Opening the Master Assembly
1. Open `cad/assembly/HyperCube_AsBuilt.sc` in SolidCraft.
2. Switch between the two configurations in the configurations table:
   - **`As_Built`** (default) — legacy `Z_Carriage_v1.1` + `Z_Carriage_clamp_v1.1` + `LM12LUU` (`614` bodies)
   - **`Redesigned_Z_Bushing`** — linked parametric `HyperCube_Z_Carriage_Printed_Bushing.sc` (`608` bodies; physically slide `Z_Endstop_Holder_APPROX` down `9.00 mm` to match the shorter `45 mm` carriage)
3. **Important:** `frame_w` (`380 mm`), `frame_d` (`343 mm`), and `frame_h` (`350 mm`) are **bare outer 2020 frame dimensions**, not printable build volume.

### Regenerating Z-Bushing STLs (Headless CLI)
```powershell
# Export 45 mm carriage at 12.52 mm bore (radial_clr = (12.52 - 12.00) / 2 = 0.260)
solidcraft-cli run --in cad/retrofits/z_bushing/HyperCube_Z_Carriage_Printed_Bushing.sc `
  --param "carriage_L=45" --param "radial_clr=0.260" `
  --out exports/stl/z_bushing/HyperCube_Z_Carriage_12mm_L45_bore_12.52mm.stl

# Export 10 mm fit-test ring at 12.50 mm bore (auto-engraves "12.50" on rear face)
solidcraft-cli run --in cad/retrofits/z_bushing/HyperCube_Z_Bushing_Fit_Test_Ring.sc `
  --param "radial_clr=0.250" `
  --out exports/stl/fit_test/Fit_Test_Ring_10mm_bore_12.50mm.stl
```

### Raw Vendor CAD Unit Traps
- `cad/hardware/sources/mcmaster/6627T67_Stepper Motor.STEP` (local/excluded): stored in **inches**.
- `cad/hardware/sources/RAMPs14.stp`: stored in **meters**.
- `cad/hardware/vitamins/ramps14.sc` (`438` bodies / `166` open non-manifold shells): visual electronics model, excluded from automated boolean interference checks.

### Running Documentation / Analysis Scripts
Use Python 3.13 (`py -3.13` on Windows; dependencies: `numpy`, `trimesh`, `scipy`, `matplotlib`, `pyyaml`, `pillow`, and `build123d` for the legacy script). Scripts resolve repo root automatically relative to `scripts/`.

---

## Roadmap

1. **Recreate Tech2C's HyperCube as built in SolidCraft** — *Complete (pending final physical measurements listed in `cad/assembly/README_APPROX_AND_OPEN.md`).*
2. **Convert remaining STL parts to clean native `.sc` and STEP** — *In progress (currently mesh-converted `.sc` shells with `0` parameters).*
3. **Retrofit the machine** — *In progress:* printed compliant Z bushings (fit-testing `12.50–12.55 mm`), planned low-cost DIY probe, and optional cable/duct updates.
4. **Make the entire assembly properly parametric** — drive frame, bed, rods, belts, and brackets from **build volume** `(build_x, build_y, build_z)` rather than outer frame dimensions, and standardize swappable module interfaces.
5. **Build a web configurator** — let builders choose build volume (e.g., `200³` to `300³ mm`) and swap modules (e.g., E3D V6 vs. Prusa hotend, metal bearings vs. printed bushings, probe options).

---

## Credits, Sources & Licences

- **Original HyperCube CoreXY 3D Printer:** Designed by **Tech2C** (Thingiverse `1752766`). Original STLs and photos live in `original/tech2c/stl/` and `references/photos/tech2c_original/`. No license file was bundled with the downloaded STLs — check Tech2C's upstream Thingiverse terms before commercial redistribution.
- **Marlin firmware reference (`original/tech2c/firmware/`):** `Configuration.h` is **GPL-3.0** (`Copyright (c) 2019 MarlinFirmware`, author `"Tech2C"`, SKR v1.3 reference config — does not match the physical printer's RAMPS 1.4). See [`original/tech2c/NOTICE.md`](original/tech2c/NOTICE.md) regarding the compiled `firmware.bin` GPL-3.0 source notice.
- **Compliant linear bushing inspiration (`references/compliant_bushing_mit/`):** **MIT License** — attribution preserved in `jxy1_scs_compliant_bushing.scad` and [`references/compliant_bushing_mit/NOTICE.md`](references/compliant_bushing_mit/NOTICE.md).
- **Community source files (`original/community/` & `cad/hardware/sources/`):** No license files were bundled with these user-supplied STLs/SCAD/STEP files (incl. `enstopmicroswitch12mm.scad`); treat upstream licenses as unverified until confirmed.
- **Excluded third-party files (kept locally via `.gitignore`, not redistributed):**
  - `references/printrbot_play/play-complete.sc` (`"license": "not decided yet"`)
  - `references/photos/community_builds/` (third-party community build photos without license)
  - `cad/hardware/sources/mcmaster/` (McMaster-Carr CAD terms restrict redistribution)
- **Git LFS note:** `*.step`, `*.STEP`, `*.stp`, and `*.STP` are tracked with Git LFS to stay safely under GitHub's 100 MB file-size limit.
