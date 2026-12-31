# HyperCube Reforged

Preserving, documenting, and redesigning **Tech2C's HyperCube** CoreXY 3D printer in **SolidCraft**.

This repository serves **two jobs kept strictly separate**:
1. **Permanent historical record of the original HyperCube** (untouched upstream STLs, measurement-backed specs, native parametric rebuilds, and the relinked as-built SolidCraft assembly).
2. **Upcoming Reforged Edition** (`reforged/`) — significant redesigns, retrofits, and build-volume parameterization live separately so anyone can always compare original vs. Reforged side-by-side.

> [!NOTE]
> **`.sc`-first policy (2026-12-31):** Active CAD work uses native SolidCraft `.sc` files (`cad/assembly/HyperCube_AsBuilt.sc` and `cad/parametric/*.sc`). Existing Git LFS `.step` exports inside `cad/assembly/` are pre-relink historical snapshots — fresh STEP regeneration is deferred until final publish.

---

## Looking for the Original HyperCube Files?

If you only want the **original Tech2C HyperCube** (for building, reference, or comparing against future Reforged changes), everything is preserved intact in these specific folders:

| What you want | Exact location |
|---|---|
| **Untouched original Tech2C STLs (`27`) & firmware ref** | [`original/tech2c/`](original/tech2c/) (`stl/`, `firmware/`, [`NOTICE.md`](original/tech2c/NOTICE.md)) |
| **Community printed mounts used on this build (`7` STLs + `.scad`)** | [`original/community/`](original/community/) |
| **Master as-built SolidCraft assembly (native parametric links, `13.63 MB`)** | [`cad/assembly/HyperCube_AsBuilt.sc`](cad/assembly/HyperCube_AsBuilt.sc) |
| **Native parametric `.sc` rebuilds of every original part (`21` core + `10` optional)** | [`cad/parametric/`](cad/parametric/) & [`cad/parametric/optional/`](cad/parametric/optional/) |
| **Pre-relink converted-mesh backup assembly (`34.12 MB`)** | [`archive/assembly/HyperCube_AsBuilt_converted_meshes.sc`](archive/assembly/HyperCube_AsBuilt_converted_meshes.sc) |
| **Legacy converted-mesh `.sc` printed parts** | [`cad/as_built/printed_parts/`](cad/as_built/printed_parts/) (plus native `Z_Endstop_Holder_APPROX.sc`) |
| **Original Tech2C reference photos** | [`references/photos/tech2c_original/`](references/photos/tech2c_original/) |
| **Measurement specs & dimensioned drawings (`34` parts, `68` PNGs)** | [`docs/design_specs/README.md`](docs/design_specs/README.md) |

---

## Current Status (2026-12-31)

| Area | Status | Details |
|---|---|---|
| **Original HyperCube specs** | Complete | [`docs/design_specs/`](docs/design_specs/README.md) — `34` specs, `34` dimensioned 4-view + Section A–A drawings, `34` shaded iso renders |
| **Parametric rebuild of original parts** | Complete | `31` native parametric `.sc` files (`21` core in `cad/parametric/` + `10` optional/legacy in `cad/parametric/optional/`), plus `3` pre-existing parametric parts (`HyperCube_Z_Carriage_Printed_Bushing.sc`, `HyperCube_Z_Bushing_Fit_Test_Ring.sc`, `Z_Endstop_Holder_APPROX.sc`) |
| **As-built master assembly** | Relinked & verified (`EST` dims) | `cad/assembly/HyperCube_AsBuilt.sc` (`13.63 MB`, down `60.1%` from `34.12 MB`) — all `23` printed parts relinked to `cad/parametric/*.sc`, `49/49` links found, `0` broken route anchors across `8` belt/cable routes, `config.rebuild_all` `failed=0` on both configs, `frame_w = 380 → 400 mm` flex verified |
| **Z-bushing retrofit** (`Redesigned_Z_Bushing`) | Testing fit | `cad/retrofits/z_bushing/HyperCube_Z_Carriage_Printed_Bushing.sc` — parametric 12-tooth compliant PLA slip bushing (`L = 45 mm`, `bore_d = 12.50 mm` w/ `88.2°` bottom relief taper); `12.52` / `12.55 mm` fit-test rings exported |
| **Reforged Edition** | Reserved | [`reforged/`](reforged/README.md) initialized and empty — ready for major redesigns (probe retrofit, unified belt planes, build-volume parameterization) without touching original files |
| **Web configurator** | Not started | Frame parameters (`frame_w`, `frame_d`, `frame_h`) are **bare outer 2020 dimensions, not build volume** |

For `APPROX` stand-ins, remaining physical `EST` measurements, known overlaps, and nozzle-reach findings, see [`cad/assembly/README_APPROX_AND_OPEN.md`](cad/assembly/README_APPROX_AND_OPEN.md).

---

## Repository Structure

| Path | Contents |
|---|---|
| [`manifest/parts.yaml`](manifest/parts.yaml) | Machine-readable parts manifest (ID, files, status, licence, geometry type, parameters, interfaces) |
| [`AGENTS.md`](AGENTS.md) | Fast-start instructions, source-of-truth order, and safety rules for AI agents |
| `original/tech2c/` | **Original HyperCube** read-only upstream STLs (`stl/`), firmware reference (`firmware/`), and [`NOTICE.md`](original/tech2c/NOTICE.md) |
| `original/community/` | User-supplied third-party STLs and OpenSCAD source (`enstopmicroswitch12mm.scad`) |
| `cad/assembly/` | Master as-built SolidCraft assembly (`HyperCube_AsBuilt.sc`), pre-relink Git LFS STEP snapshots, screenshots, and [`README_APPROX_AND_OPEN.md`](cad/assembly/README_APPROX_AND_OPEN.md) |
| `cad/parametric/` | Native parametric `.sc` rebuilds of the original HyperCube (`21` core + `10` in `optional/`) |
| `cad/as_built/printed_parts/` | Preserved converted-mesh `.sc` shells + native `Z_Endstop_Holder_APPROX.sc` |
| `cad/retrofits/z_bushing/` | Parametric printed compliant-bushing Z carriage, fit-test ring, STEP export, and preview |
| `cad/hardware/` | Shared COTS vitamin `.sc` files (`vitamins/`) and raw vendor STEP/STP/`.sc` models (`sources/`; `mcmaster/` git-ignored) |
| **`reforged/`** | **Dedicated workspace for upcoming Reforged Edition** (`assembly/`, `parts/`, `exports/`, `docs/`, [`README.md`](reforged/README.md)) |
| `exports/` | Printable outputs: `stl/z_bushing/`, `stl/fit_test/`, `3mf/`, `gcode/`, and `slicer_profiles/` |
| `docs/` | Legacy rev-eng docs (`Assembly.md`, `BOM.csv`, `OpenQuestions.md`, `PlayReferenceAnalysis.md`, `Verification.md`, `assembly.yaml`), `parts/`, **`design_specs/`**, **`agent_context/`** (`Vernier_Context.md`, `Mandrel_Context.md`), `data/`, `renders/`, and `print_logs/` |
| `references/` | Photos (`my_printer/`, `tech2c_original/`, git-ignored `community_builds/`), MIT compliant-bushing inspiration (`compliant_bushing_mit/`), and git-ignored `printrbot_play/` |
| `scripts/` | Python measurement, kinematics, rendering, and documentation scripts (portable `ROOT` via `__file__`) |
| `archive/` | Preserved historical items (nothing deleted): `assembly/`, `converted_meshes/`, `agent_context/`, `duplicates/`, `legacy_build123d/`, `legacy_docs/`, `unused_cad/` |

---

## How to Open & Rebuild the CAD

### Requirements
- **SolidCraft `0.78.0`** (GUI or `solidcraft-cli`)
- **`techsquid-extrusions` plugin** (generates all 15 T-slot 2020 extrusions; pass `--keep-plugin-approvals` when running headless via `solidcraft-cli`)
- **Git LFS** (optional right now — only needed if you pull the older pre-relink `.step` snapshots via `git lfs pull`)

### Opening the Original As-Built Assembly
1. Open `cad/assembly/HyperCube_AsBuilt.sc` in SolidCraft.
2. Switch between the two configurations:
   - **`As_Built`** (default) — `Z_Carriage_v1.1` + `Z_Carriage_clamp_v1.1` + `LM12LUU` (all printed parts now native parametric `.sc` pinned to exact as-built config rows; real-printer olive-green, off-white, and pink colors applied at assembly level)
   - **`Redesigned_Z_Bushing`** — linked parametric `HyperCube_Z_Carriage_Printed_Bushing.sc` (physically slide `Z_Endstop_Holder_APPROX` down `9.00 mm` to match the shorter `45 mm` carriage)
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

1. **Recreate Tech2C's HyperCube as built in SolidCraft** — *Complete (pending final physical `EST` measurements in `cad/assembly/README_APPROX_AND_OPEN.md`).*
2. **Document & rebuild every STL as a native parametric `.sc` part** — *Complete (`34` specs in `docs/design_specs/`, `31` new native parametric `.sc` files in `cad/parametric/`, master assembly relinked!).*
3. **HyperCube Reforged Edition (`reforged/`)** — *Next:* significant redesigns kept separate from the original baseline (printed compliant bushings, low-cost DIY probe, unified belt-plane spacing, symmetric carriages, clean cable management).
4. **Drive geometry from build volume** — derive frame, bed, rods, belts, and brackets from `(build_x, build_y, build_z)` rather than outer frame dimensions, and standardize swappable module interfaces.
5. **Build a web configurator** — choose build volume (e.g., `200³` to `300³ mm`) and swap modules (e.g., E3D V6 vs. Prusa hotend, metal bearings vs. printed bushings, probe options).
6. **Publish final STEP exports** — regenerate Git LFS `.step` exports from the finalized `.sc` assemblies at publish time.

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
