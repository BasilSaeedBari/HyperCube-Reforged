# HyperCube — Reforged Edition Workspace

> **Status:** Initialized and empty (reserved for upcoming **Reforged Edition** redesign work).

This folder is strictly separated from the **original HyperCube historical baseline** so anyone visiting this repository can always open, print, or compare the original Tech2C HyperCube alongside the Reforged Edition.

## Rule: Keep the Original Baseline Intact
- Do **not** overwrite files in `original/`, `cad/assembly/`, `cad/parametric/`, `cad/as_built/`, or `archive/` with Reforged Edition redesigns.
- Put **all** Reforged Edition changes inside this `reforged/` directory (while linking shared unchanged vitamins from `../cad/hardware/vitamins/` where appropriate).

## Planned Layout
| Subfolder | Purpose |
|---|---|
| `reforged/assembly/` | Future Reforged Edition master SolidCraft assembly (`.sc`) |
| `reforged/parts/` | Redesigned & modified parametric `.sc` parts (e.g., unified belt planes, probe retrofit, symmetric carriages, build-volume-driven frame) |
| `reforged/exports/` | Printable `.stl` / `.3mf` exports for Reforged Edition builds |
| `reforged/docs/` | Design notes, comparison logs vs. original HyperCube, print/test results |

## Looking for the Original HyperCube Instead?
See the root [README.md](../README.md#looking-for-the-original-hypercube-files) for direct links to the untouched upstream STLs, the relinked native parametric as-built assembly (`cad/assembly/HyperCube_AsBuilt.sc`), and the `34` part design specs (`docs/design_specs/`).
