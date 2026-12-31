# E3D V6 1.75 mm Hotend — Source & Licence Notice

## Active Assembly (`../e3d_v6_hotend.sc`)

The active `cad/hardware/vitamins/e3d_v6_hotend.sc` (`724 KB`, `9` closed watertight solids) linked by `cad/assembly/HyperCube_AsBuilt.sc` (component `225`, `E3D_V6`) was built from:

- **`references/e3d v6 (SolidCraft)/e3d v6.sc`** (STEP-converted assembly via `dutchman`, `7` closed solids: 11-fin heatsink, heatbreak, heater block, 0.4 mm nozzle, contoured blue clip-on fan shroud, 3010 fan frame, and 7-blade impeller).
- **Upstream source & credit:** GrabCAD Community Library — [E3D V6 Hotend](https://grabcad.com/library/e3d-v6-hotend-3/details?folder_id=3904724) (open-source community CAD intended for reuse in other assemblies; E3D V6 itself is an open-source hotend design). Credit belongs to the GrabCAD uploader at that link. *(The SolidWorks/STEP header leaves the author field blank; add the author's display handle here if desired when viewing the profile.)*
- **Added `APPROX` solids:** `Bowden_Collet_APPROX` (brass cylinder `Ø10 × 8 mm`, `Z = +6.0..+14.0 mm`) and `Bowden_Collet_Clip_APPROX` (black plastic `Ø8 × 3 mm`, `Z = +14.0..+17.0 mm`, top world `Z = 299.30 mm`) matching `references/photos/my_printer/WhatsApp Image 2026-12-29 at 9.29.24 PM.jpeg` so `Bowden_PTFE_Tube` seats cleanly.
- **Omitted visual-only details:** heater cartridge, thermistor, and their wire leads.
- **Orientation & datum (matched to `e3d_v6_hotend_APPROX.sc` and real printer photo):**
  - Groove mount top (`Revolve1 (e3d heatsink)`): local `Z = +6.000 mm` (world `Z = 288.300 mm`, `0.000 mm` delta)
  - Clip-on shroud + 3010 fan face `-Y` (front); `Fan_3010_APPROX:1` (occ `229`) is suppressed in both configs of `HyperCube_AsBuilt.sc` to prevent double-fan overlap
  - Heater block rotated so horizontal clamp slot faces `-Y` (front) and heater bore + thermistor hole + M3 grub screw face `+X` (right, toward RAMPS/extruder)
  - 0.4 mm brass nozzle tip: local `Z = -55.300 mm` (world `Z = 227.000 mm`, **`-1.100 mm`** vs legacy `E3D_V6_APPROX` at `228.100 mm`)

## Preserved CC0-1.0 Alternative Parts (`cad/hardware/vitamins/e3d_v6/`)

The 4 standalone `.sc` files in this folder were copied from `references/e3d-v6-hotend (SolidCraft)/` (converted from SolidWorks `.SLDPRT` via `dutchman 0.6.6`, with stale inherited SolidWorks face-color overrides cleared and PBR body appearances applied):

- `V6-175-SINK.sc` (heatsink, 42.70 mm tall, Ø16 / Ø12 groove mount, Ø22.3 fins)
- `V6-175-BREAK.sc` (heatbreak, 21.90 mm tall, Ø6.95 max OD)
- `V6-BLOCK.sc` (heater block, 20.0 × 16.0 × 11.5 mm)
- `V6-NOZZLE-175-035.sc` (0.35 mm brass nozzle, 12.50 mm tall, 7.0 mm hex AF)

Upstream source: **Printables `#301726` — E3D V6 1.75 hotend by EA3D** (2022-10-24), **Creative Commons Public Domain (`CC0-1.0`)** — commercial use, remixing, and redistribution permitted without attribution. These 4 files remain available as a clean-room CC0-1.0 fallback if a verified public-domain licence is required; note they carry `56` total `SmBrep::Test #59/#82` edge-tolerance warnings across the 4 helical-thread imports (whereas the active `e3d v6.sc` STEP assembly has `0` warnings on all 4 hotend solids and only `8` minor edge-tolerance warnings on `Fillet2` shroud).
