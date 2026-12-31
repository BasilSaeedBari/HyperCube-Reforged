# HyperCube Reforged — Web Viewer Simplification & Reuse Plan

> **Purpose:** Actionable, agent-ready blueprint for building a **clean, focused, non-overwhelming** 3D printer configurator/viewer on our website by reusing the best code patterns from [`Psych0h3ad/3d-print-rig`](https://github.com/Psych0h3ad/3d-print-rig) (commit `ec8ae2e`).
> **Companion doc:** [`3D_PRINT_RIG_ARCHITECTURE.md`](3D_PRINT_RIG_ARCHITECTURE.md) (full technical teardown & license audit).
> **Scope rule:** Planning & handoff docs only — no website code or CAD redesigned here.

---

## 1. Core Architectural Shift: Static Voron Matrix → Parametric HyperCube Reforged

`3d-print-rig` switches between **pre-exported static `.glb` assemblies** for 73 fixed printers.
**HyperCube Reforged** has a *different* core value proposition:

1. **One flagship printer** (plus optional side-by-side switch to the **Original Tech2C HyperCube** baseline for history/comparison).
2. **Real build-volume sizing** — NOT just outer frame dimensions! Remember the repo rule: **`frame_w / frame_d / frame_h` ≠ printable build volume** (original baseline bare 2020 outer frame is `380 × 343 × 350 mm`).
3. **Pakistan-first local BOM** — smooth rods (`Ø10` X/Y, `Ø12` Z), `635ZZ` + inner-race-shimmed washers, stock `300 mm` T8 leadscrew, universal `LM10UU/LUU` pockets with snap-in printed sleeves, `BFPTouch` (CC BY 4.0), dual corner options (`blind_joint | 3way_printed`).

### Recommended Hybrid 3D Strategy for v1 (Fast, Zero Server, No WASM CAD!)

Don't try to run SolidCraft/OpenCASCADE in the browser on v1. Instead, pair `3d-print-rig`'s **lightweight Three.js r180 shell** with **simple procedural frame/rod scaling**:

- **Fixed-geometry subassemblies** exported once from SolidCraft (`.sc` → `.glb.gz`):
  - Corners (`blind_joint` plates *or* `3-way-2020` brackets)
  - `XY_Motor` mounts, `XY_Idler` mounts, `XY_Joiner`s (`Ø10` + `635ZZ`)
  - Toolhead core + hotend front (`E3D V6`, future `Prusa`) + `BFPTouch` module + X microswitch
  - Z-axis brackets, Z motor mount, `Z_Carriage`s (`Ø12` dual-land), bed frame corners
- **Procedurally sized elements** generated live in Three.js whenever the user changes **Build Volume** (`200–300 mm` presets):
  - All `12×` 2020 aluminum extrusion bars (exact outer `frame_w / frame_d / frame_h` from Part 2 math!)
  - Smooth rods (`Ø10` X/Y, `Ø12` Z) + `T8` leadscrew (`300 mm` stock) + build plate (`build_x × build_y`)
  - **Dynamic CoreXY belts** using `3d-print-rig`'s **`circleBeltRoute()`** from `v0-belts.mjs`!
  - Optional Bowden PTFE tube & hotend cable arc using `CatmullRomCurve3` (`flexible.js` pattern)
- **Generated offline & downloaded locally** (or later via SolidCraft CLI batch / pre-baked preset zips):
  - Exact **cut list** (extrusion lengths + rod lengths + leadscrew check + belt length per loop)
  - Exact **BOM + PKR estimate**
  - Printable `.stl`/`.3mf` pack + `.sc` source links

---

## 2. Keep / Strip / Change / Add Matrix

### ✅ KEEP & REUSE (from `3d-print-rig`, Credit Required)

| Item | Source File(s) in `3d-print-rig` | License | Why Keep It |
|---|---|---|---|
| **Vendored Three.js r180** | `site/viewer/vendor/` (`three.module.js`, `GLTFLoader`, `OrbitControls`, `RoomEnvironment`) | MIT | Zero bundler / zero CDN breakage / fast static hosting. |
| **Gzip + SHA-256 GLB loader** | `site/viewer/model-loader.js` | 3D Print Rig 1.1 | Handles hosts that auto-gunzip + verifies integrity + progress UI + `AbortSignal`. |
| **CAD→Three.js transform** | `cadPoint(p) = [x/1000, z/1000, -y/1000]` | Pattern | Exact match for HyperCube Reforged (`mm`, right-handed, `+Z` up, `+Y` rear). |
| **Dynamic CoreXY belt solver** | `site/viewer/v0-belts.mjs` (`circleBeltRoute`, `beltGeometry`) | 3D Print Rig 1.1 | 35 lines of exact common-tangent math — works cleanly with `Ø19 mm` `635ZZ` + `20T` pulleys! |
| **Semantic role recoloring** | `site/viewer/appearance.js` | 3D Print Rig 1.1 | `base` / `accent` / `frame` pickers + **protected mesh guard** (never tints rods/screws/glass/motors) + `localStorage`. |
| **Responsive camera + presets** | `site/viewer/responsive-camera.mjs` + `export-camera.mjs` | 3D Print Rig 1.1 | Smooth mobile/desktop resize + `Iso / Front / Top / Toolhead` views. |
| **Click-to-load embed shell** | `site/embed/embed.mjs` + `site/viewer/embed-contract.mjs` | 3D Print Rig 1.1 | **Huge UX win:** shows a lightweight cover + `Load 3D model` button so pages don't spin up WebGL automatically. |
| **Offscreen PNG export** | `site/viewer/render-export.js` | 3D Print Rig 1.1 | Lets builders save clean transparent/studio PNGs of their configured printer (trim angle inputs to basic `Current view` + `Transparent bg`!). |
| **Variant resolver (trimmed)** | `site/viewer/configuration-model.js` | 3D Print Rig 1.1 | Only if you offer `>1` machine/head option — keeps incompatible combos impossible. |

### ❌ STRIP (Removes Clutter & User Confusion)

- **73-machine gallery, vendor/family chooser, search & favorites** (`machines.js`, `machine-finder.mjs`)
- **Room / furniture layout planner** (`site/layout/`)
- **Multi-toolchanger banks** (`StealthChanger`, `INDX`, `MadMax`, `changer-bank*.js`)
- **G-code / virtual firmware preview** (`gcode-panel.js`, `gcode-preview.mjs`)
- **Disco XXL LED animation / dark-room mode** (`lighting.js`, `#night`, rainbow modes)
- **V0.2 / Trident step-by-step assembly manual workbenches** (`v0-installations.mjs`, `trident-panel-manual.mjs`)
- **8-language pipeline** (`localization/`, `locales/*` — ship English-only v1!)
- **Watchtower sponsor badge, GA4 analytics, CAD wallpaper generator** (`site/fun/`)
- **Complex `Draft → Apply / Discard / Restore` staging ceremony** (for 3–5 simple options, **apply immediately** with smooth updates; draft staging only makes sense when swapping 15-part Voron toolchangers!)
- **Advanced CNC anodizing / rear exhaust / stealth skirts / 4-way contact-switch focus buttons**
- **All third-party Voron / SIBOOR / Xol / Phaetus GLB assets** (avoid bloat AND license pitfalls!)

### 🔄 CHANGE (Adapt to HyperCube Reforged)

| From `3d-print-rig` | To HyperCube Reforged |
|---|---|
| `machine` picker with 73 entries | Single clean toggle: **`Reforged PK`** (default) vs **`Original Tech2C Baseline`** (historical comparison) |
| Static `Gantry / Toolhead / Hotend / Extruder / Probe / Carriage / Board / Cooling` menus | **4–5 plain-English controls:**<br>1. **Build Volume** (`200×200`, `220×220`, `250×250`, `300×300`, custom `Z` capped by stock `300 mm` T8 leadscrew)<br>2. **Frame Corners** (`Blind / Shadow Joint` vs `3-Way Printed`)<br>3. **Linear Bearings** (`Printed Sleeves` vs `Steel LM10UU/LUU` — same pocket!)<br>4. **Probe** (`BFPTouch` vs `Inductive / None`)<br>5. **Hotend** (`E3D V6` default; `Prusa` marked *Coming Soon*) |
| Fixed `X / Y / Z` sliders with homing-switch contact telemetry | Optional collapsed **Motion Preview** (`X / Y / Z` sliders + 1 `Demo` play/pause button) |
| Complex hex + preset + CNC + frame + export color panel | **3 swatches** (`Primary Printed`, `Accent Printed`, `Frame: Black / Silver`) + `Reset` |
| Static `STEP` release button pointing to Voron kits | **`Download` button** with **Cut List (CSV/TXT)**, **BOM (CSV + PKR est.)**, **STL/3MF link**, and **SolidCraft `.sc` link** *(STEP deferred until publish per repo `.sc`-first policy!)* |
| `site/APPROVED_DELIVERY.json` (huge multi-vendor hash matrix) | Small `assets/manifest.json` pinning our own `.glb.gz` files + SHA-256 |

### ➕ ADD (Unique Value for HyperCube Reforged)

1. **Live Spec Readout Strip** (always visible under/beside model):
   - Outer frame size (`frame_w × frame_d × frame_h mm` — clearly labeled **Outer 2020 Frame**, *not* build volume!)
   - Printable volume (`build_x × build_y × build_z mm`)
   - Leadscrew check (`Stock 300 mm T8` status badge — warns if user requests `Z` beyond stock leadscrew travel)
   - Estimated belt length (`~XXXX mm × 2 loops`)
   - Rough **Pakistan BOM estimate (PKR)**
2. **Cut List & Drilling Guide Panel** (printable/copyable):
   - Exact 2020 rail cut quantities & lengths
   - Smooth rods (`Ø10 mm` X/Y, `Ø12 mm` Z) + `T8×300` leadscrew
   - If `Blind / Shadow Joint` selected: reminds builder about `Ø5.5 mm` access hole + HSS `M5` tap + printed drill-guide jig + flat shear plates/panels
3. **One-Click Share URL** (short query string):
   - Example: `?v=1&model=reforged&bv=220x220x220&corner=blind&bearing=printed&probe=bfptouch&c1=4f5d3e&c2=e5e0d8`
   - Clean, human-readable, preserves IDs so shared links never break.
4. **Honest Compatibility Disclaimer** (compact footer note, borrowing `3d-print-rig`'s best practice):
   - *"Interactive CAD preview only. Always verify frame cut squareness, clearances, and local extrusion ID before cutting/printing."*
5. **SolidCraft Export Pipeline Script** (separate helper inside this repo later):
   - Exports each fixed subassembly from `.sc` → `.glb` (preserving neutral part names mapped to `base` / `accent` / `frame` / `protected`), gzips it, and emits `assets/manifest.json` with SHA-256 hashes.
6. **Credits / Licenses Modal** (concise, clean):
   - Tech2C original HyperCube attribution
   - **`3D Print Rig` by Psych0h3ad** attribution + link + `LicenseRef-3D-Print-Rig-1.1`
   - `Three.js` MIT notice
   - `BFPTouch` (Bruno Porto, CC BY 4.0)
   - `compliant_bushing_mit` (MIT)

---

## 3. Target Minimal UI Wireframe (Non-Overwhelming!)

```text
+-------------------------------------------------------------------+
| [Logo] HyperCube Reforged      [Reforged PK | Original]   [Credits]|
+--------------------------------------------+----------------------+
|                                            | 1. Build Volume      |
|                                            |  [200] [220] [250]   |
|             3D WebGL Canvas                |  Z: 220 mm (300 T8)  |
|                                            |                      |
|   (Click-to-load cover when embedded!)     | 2. Options           |
|                                            |  Corners:  [Blind v] |
|                                            |  Bearings: [Print v] |
|                                            |  Probe:    [BFP   v] |
|                                            |  Hotend:   [E3D V6]  |
|                                            |                      |
|                                            | 3. Colors            |
|   [Iso] [Front] [Top] [Head]   [Motion ▸]  |  Primary [●] Accent [●]|
|                                            |  Frame: [Black|Silv] |
+--------------------------------------------+----------------------+
| Outer Frame: 380×343×350 mm · Print: 220³  | [Cut List] [Share]   |
| Belt: ~1224 mm ×2 · Est. Cost: ~PKR XX,XXX | [Download Files]     |
+-------------------------------------------------------------------+
```

**Mobile layout:** Canvas pinned top (`50–60 vh`), single collapsible drawer below (`Options` / `Colors` / `Cut List`), sticky `[Download Files]` button.

**Progressive disclosure:** Keep **Motion Preview** (`X/Y/Z` sliders + `Demo`), **Display toggles** (`Grid`, `Belts & Cables`, `Toolhead`), and **PNG Export** inside a single collapsed `View & Motion ▸` section so first-time visitors see **only ~6 clean controls**!

---

## 4. Required Attribution & License Text (Copy-Paste Ready)

Include this in the website's **Credits / Licenses dialog**, **About page**, and **repo `README.md`** (plus bundle `LICENSE_3D_PRINT_RIG.txt` and `THREE_LICENSE.txt` alongside the viewer files):

```markdown
## Credits & Third-Party Licenses

- **3D Viewer Architecture & Utilities:** Adapted from
  [3D Print Rig by Psych0h3ad](https://github.com/Psych0h3ad/3d-print-rig)
  (`Copyright (c) 2026 Psych0h3ad`), used under the
  [3D Print Rig License 1.1](https://github.com/Psych0h3ad/3d-print-rig/blob/main/LICENSE)
  (`SPDX-License-Identifier: LicenseRef-3D-Print-Rig-1.1`).
  Modified for HyperCube Reforged by removing multi-printer/Voron catalogs and
  simplifying controls for parametric rod-based CoreXY sizing.
  *(If reusing `step-surface-writer.mjs` / `zero-area` / `rebuild`, also include
  Psych0h3ad's MIT notice from `site/licenses/step-surface-code-mit.txt`.)*

- **3D Rendering Engine:** [Three.js r180](https://github.com/mrdoob/three.js/tree/r180)
  (MIT License).

- **Original Printer Baseline:** HyperCube by Tech2C (preserve upstream notices
  from `original/tech2c/NOTICE.md`).

- **Bed Probe (Reforged PK):** [BFPTouch](https://www.printables.com/model/454827-bfptouch-poors-man-bltouch-a-simple-cheap-neat-pre)
  by Bruno Porto (CC BY 4.0).

- **Compliant Printed Bushing Reference:** MIT License (see
  `references/compliant_bushing_mit/NOTICE.md`).
```

> [!WARNING]
> **Do NOT bundle any `.glb` or `.step` files from `3d-print-rig`'s release assets.** Several upstream parts carry `CC BY-NC-SA 4.0` (Xol Toolhead) or **unconfirmed redistribution terms** (SIBOOR Trident JUNE, SIBOOR V2.4, Phaetus Rapido 2). Only reuse Psych0h3ad's **viewer code/patterns** + Three.js MIT, paired with **our own** HyperCube GLB exports.

---

## 5. Copy-Paste Starter Brief for the Website Project Agent

You can hand the block below directly to the AI agent working on your website repo:

```text
Build a minimal, fast, static 3D configurator viewer for HyperCube Reforged,
adapting proven patterns from https://github.com/Psych0h3ad/3d-print-rig
(commit ec8ae2e) — NOT its full 73-machine bloat.

Read these two reference docs first (from the HyperCubePartsRedesign repo):
- reforged/docs/3D_PRINT_RIG_ARCHITECTURE.md
- reforged/docs/WEB_VIEWER_SIMPLIFICATION_PLAN.md

Hard requirements:
1. Stack: Vanilla ES modules + vendored Three.js r180 (MIT), zero heavy bundler
   unless the host site already mandates one. Convert CAD coords (mm, right-handed,
   Z-up, +Y rear) to Three.js (m, Y-up) via: [x/1000, z/1000, -y/1000].
2. Reuse selectively from 3d-print-rig (under 3D Print Rig License 1.1 + MIT):
   - model-loader.js (gzip + SHA-256 integrity + DecompressionStream fallback)
   - v0-belts.mjs (circleBeltRoute() analytical CoreXY belt tangent solver)
   - appearance.js (role-based base/accent/frame recoloring + protected-mesh guard)
   - responsive-camera.mjs (stable resize/mobile panel collapse)
   - embed.mjs pattern (click-to-load cover button before booting WebGL)
3. Strip EVERYTHING else: no 73-machine gallery, no room layout planner, no
   toolchanger banks, no G-code simulator, no Disco RGB, no 8-language pipeline,
   no Watchtower sponsor badge, no draft/apply staging ceremony, and ZERO
   third-party Voron/SIBOOR/Xol/Phaetus GLB assets.
4. Expose only 4–5 clean first-screen controls:
   - Machine toggle: Reforged PK (default) | Original Tech2C Baseline
   - Build Volume presets (200 / 220 / 250 / 300 mm, Z capped by stock 300 mm T8)
   - Corners: Blind/Shadow Joint | 3-Way Printed
   - Bearings: Printed Sleeves | Steel LM10UU/LUU (universal Ø19 mm pocket)
   - Probe: BFPTouch (BLTouch footprint) | None/Inductive
   - Colors: Primary, Accent, Frame (Black/Silver) + Reset
   Put Motion Preview (X/Y/Z + Demo), Display toggles, and PNG export inside a
   collapsed "View & Motion" section.
5. Always distinguish outer 2020 frame dimensions (frame_w × frame_d × frame_h)
   from printable build volume. Never label 380×343×350 mm as build volume!
6. Show a live spec strip + Cut List modal (2020 cuts, Ø10/Ø12 rods, T8×300,
   belt length ×2, rough PKR BOM) + Share URL (?v=1&...) + honest preview disclaimer.
7. Include full attribution & licenses in Credits/About and keep
   LICENSE_3D_PRINT_RIG.txt + THREE_LICENSE.txt with the viewer:
   - 3D Print Rig by Psych0h3ad (LicenseRef-3D-Print-Rig-1.1)
   - Three.js r180 (MIT)
   - HyperCube by Tech2C
   - BFPTouch by Bruno Porto (CC BY 4.0)
8. Do NOT invent final Reforged part geometry — wire placeholder parametric
   2020 extrusions/rods/plate + a clean GLB manifest contract so real SolidCraft
   exports drop straight into assets/ later.
```

---

## 6. Open Decisions Before Building the Website Viewer

1. **Where will the viewer live?** Standalone page on GitHub Pages, or embedded inside an existing framework site (Next.js / Astro / React) via the click-to-load `iframe` shell?
2. **Exact Build Volume → Outer Frame math:** Derive and lock the Part 2 formulas in `reforged/docs/` first (anchored to `leadscrew_l = 300 mm`, `Ø10 mm` X/Y, `Ø12 mm` Z, `635ZZ` `Ø19 mm` OD idlers, and `BFPTouch` offset) so the website's live calculator matches SolidCraft 1:1.
3. **PKR price table:** Maintain a tiny editable `bom_prices_pkr.json` file (separate from viewer code!) so local prices can be updated without touching JS.
4. **SolidCraft → GLB export naming convention:** Agree on mesh/node tags (`role:base`, `role:accent`, `role:frame`, `role:protected`) when Reforged CAD starts so `appearance.js` recolors automatically.
5. **Local clone cleanup:** The analyzed `3d-print-rig` repo (`~65 MB`, shallow clone `ec8ae2e`) is currently stored in conversation scratch storage outside this repo — leave untouched or delete anytime; this repo stays clean.
