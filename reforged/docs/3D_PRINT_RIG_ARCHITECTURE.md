# 3D Print Rig — Technical Architecture & License Audit

> **Purpose:** Ground-truth teardown of [`Psych0h3ad/3d-print-rig`](https://github.com/Psych0h3ad/3d-print-rig) so another agent can reuse its best patterns, modules, and attribution properly in our **HyperCube Reforged** web viewer without wading through 73 machines and 1,984 files.
> **Snapshot analyzed:** commit `ec8ae2e` (`Merge pull request #150 from Psych0h3ad/codex/rig-ux-20261228`)
> **Example URL inspected:** `https://psych0h3ad.github.io/3d-print-rig/viewer/?lang=en&machine=siboor_trident_350`
> **Companion doc:** [`WEB_VIEWER_SIMPLIFICATION_PLAN.md`](WEB_VIEWER_SIMPLIFICATION_PLAN.md) (what to keep, strip, change, add, attribute, and the copy-paste brief for the website agent).
> **Scope rule:** Documentation only — no viewer code or CAD files have been added or modified.

---

## 1. Key Finding: How It Actually Does "CAD Generation"

**It does NOT run a parametric CAD kernel in the browser.** There is no OpenCASCADE/WASM, CadQuery, or solid B-rep rebuild on the client.

Instead, `3d-print-rig` uses a **hybrid pre-exported mesh + declarative JSON matrix + procedural kinematics** architecture:

```mermaid
flowchart LR
    A["Offline Native CAD<br/>(STEP / STL assemblies)"] --> B["Offline Export Pipeline<br/>(external to Git repo)"]
    B --> C["Static .glb / .glb.gz +<br/>assembly_manifest.json +<br/>configurations.json +<br/>flexible_routes.json +<br/>COLOR_OPTIONS.json"]
    C --> D["GitHub Releases zip (851 MB)<br/>or companion Pages repo"]
    D --> E["Browser ES Modules +<br/>Vendored Three.js r180<br/>(no bundler / no build step)"]
    E --> F["Procedural Overlays:<br/>- Dynamic belt tangents<br/>- Catmull-Rom PTFE/CAN tubes<br/>- Articulated drag chains<br/>- Role-based color recoloring<br/>- Offscreen PNG & Faceted STEP"]
```

| Layer | What Runs Where | Details |
|---|---|---|
| **Static part geometry** | Pre-exported **offline** | `.glb` / `.glb.gz` meshes packaged outside Git (`viewer-models.zip`, `851 MB` on GitHub Releases, plus companion repo `3d-print-rig-community-models` for extra kits like `siboor_trident_300`). |
| **Part metadata & motion class** | Static JSON (`assembly_manifest.json`) | Maps each mesh `part_key` to `group`, `bounds_mm`, `motion` (`fixed`, `xy`, `y`, `z`, `reference_flexible`), hinge axes, and Z-guide / transparent-panel lists. |
| **Valid combinations** | Static JSON (`configurations.json` / `ASSEMBLY_CONFIGURATIONS.json`) | Explicit list of **pre-registered** variants (never arbitrary Cartesian cross-products). Changing one dropdown runs `resolveVariant()` to pick the closest registered tuple and flags automatic **companion changes**. |
| **Kinematics & motion preview** | Client JS (`app.js`, `trident-motion.mjs`) | Translates mesh groups (`dx`, `dy`, `z`) and interpolates endstop lever/plunger contact curves from JSON. No physics or collision engine in the browser. |
| **Belts (dynamic)** | Client JS (`v0-belts.mjs`, `trident-belts.mjs`) | **`circleBeltRoute()`** computes exact analytical common tangents between oriented circles (`turn = ±1`) and regenerates smooth 3D `BufferGeometry` strips (`BELT_THICKNESS = 1.38 mm`, `BELT_WIDTH = 6 mm`) whenever `dy` changes. |
| **PTFE / cables / drag chains** | Client JS (`flexible.js`) | Regenerates `THREE.TubeGeometry` along `CatmullRomCurve3` (centripetal), solves exact U-route arc length for articulated drag-chain links (rejecting negative straight legs), and vertex-weights stock belt meshes via `beltWeights()`. |
| **STEP export (baseline)** | Static download link (`step-download-admission.mjs`) | Points to pre-built `.step.zip` archives hosted on GitHub Releases. |
| **STEP export (custom toolhead)** | Client JS (**MIT-licensed** 3-file generator) | Writes **faceted open-shell surface STEP** directly from displayed WebGL mesh triangles (`Float32` positions + indices, integer zero-area check, Z-up mm). **Not** watertight solids / B-rep. Hard caps: `150,000` triangles, `80 MiB` output. |
| **Image export** | Client JS (`render-export.js`) | Offscreen `WebGLRenderTarget` up to `3840 px` (clamped by `maxTextureSize` / `4096`), MSAA up to `4×`, optional transparent background, custom azimuth/elevation/roll/distance. |

---

## 2. Repo Size & Tech Stack Breakdown

Measured at commit `ec8ae2e`:

| Folder | Files | Size | Role |
|---|---:|---:|---|
| `site/` | 1,244 | 40.31 MB | Entire deployed static site (`site/viewer/` alone = 469 files / 13.1 MB; `site/licenses/` holds ~87 third-party license folders!) |
| `docs/` | 136 | 11.14 MB | Machine guides, review records, `THIRD_PARTY_NOTICES.md`, `MACHINE_REVIEW_COVERAGE.json` (`73` machines) |
| `scripts/` | 586 | 10.18 MB | `build_site.py` (`MAX_SITE_BYTES = 990_000_000`), inventory/checksum audits, `354` `test_*.mjs` regression scripts |
| `localization/` | 10 | 3.97 MB | Shared string catalog compiling into `site/viewer/locales/*.mjs` |
| `.github/` | 3 | <0.01 MB | CI checks & GitHub Pages deployment |

**Runtime stack (zero bundler, pure browser ES modules):**
- **Three.js `r180` (`0.180.0`, MIT)** vendored directly under `site/viewer/vendor/` and `site/viewer/vendor-r180/` (`GLTFLoader`, `OrbitControls`, `RoomEnvironment`, `RectAreaLightUniformsLib`, `BufferGeometryUtils`).
- **Import map** in HTML: `{"imports":{"three":"./vendor/three.module.js"}}`.
- **Native HTML `<dialog>` / `<details>`**, CSS custom properties, no React/Vue/Vite/Tailwind.
- **Asset integrity:** `model-loader.js` fetches `.glb.gz`, verifies SHA-256 of compressed and decoded bytes via Web Crypto (`crypto.subtle.digest`), and falls back cleanly if the host already transparently decompressed `Content-Encoding: gzip` (checks magic bytes `0x1f 0x8b`, uses browser `DecompressionStream('gzip')`).
- **Languages:** `8` total — `ja` (baked into original source text), `en` (default display), plus lazy-loaded `es`, `ko`, `ru`, `de`, `zh-Hans`, `zh-Hant` (`site/viewer/locales/manifest.mjs`).
- **Catalog scale:** `73` available machines (`site/assets/machines/index.json`, schema `machine-thumbnails/113`, static `320×240` `.webp` cards so the gallery never boots WebGL).

---

## 3. Coordinate Convention (Matches HyperCube Reforged!)

`3d-print-rig` converts right-handed CAD coordinates (**mm, Z-up**) into Three.js world coordinates (**meters, Y-up**) with one helper (`flexible.js`, `app.js`):

```js
// CAD [x, y, z] in mm (Z-up) -> Three.js [x, z, -y] in meters (Y-up)
const cadPoint = p => new THREE.Vector3(p[0] / 1000, p[2] / 1000, -p[1] / 1000);
```

- HyperCube Reforged uses **mm, right-handed, `+X` right, `+Y` rear, `+Z` up** — this exact `cadPoint()` mapping transforms SolidCraft exports directly into Three.js with `+Z` pointing up and `+Y` going away from the front viewer (`-Z` in Three.js).

---

## 4. How `siboor_trident_350` Specifically Works

Opening `/viewer/?lang=en&machine=siboor_trident_350` boots `site/viewer/index.html` → `workspace-router.mjs` → `bootstrap.js` → `app.js` → `siboor-machine.mjs`:

1. **Loads 7 files in parallel** (`siboor-machine.mjs`):
   - `assembly_manifest.json` (part keys, `group`, `motion`, `Z_guide_registration`, `transparent_panels`, `door_hinge_axis_mm`, `endstop_registration`, `flexible_assembly_notes.PTFE_points`)
   - `flexible_routes.json` (`chain_centres`, `chain_pitch_mm`, `frame_bounds_xy_mm`, `can_fixed_endpoint_mm`, `size_mm`)
   - `SIBOOR_Trident_350.glb` (`.gz` from `viewer-models.zip` release asset)
   - `Endstop_Mechanisms.glb` (`.gz` separate dynamic switch assembly)
   - `COLOR_OPTIONS.json` (groups `base`, `accent`, `frame`, `cnc_keys`, `optional_printed_roles`, `presets`, `default_inputs`)
   - `ASSEMBLY_CONFIGURATIONS.json` (registered gantry/head/hotend/extruder/probe variants)
   - `R2_ENDSTOP_REGISTRATION.json` (alternative endstop coordinates when swapping to Trident R2 gantry)
2. **Additional dynamic layers loaded on demand:**
   - `loadMachineHeadCatalog()`, `loadMonolithMachines()`, `setupChangerBank()`, `loadSource47Data()` (exact 47-link chain bindings for specific toolheads), `setupLighting()` (Disco XXL LED mod).
3. **Every UI control exposed in `index.html` (why it feels overwhelming):**
   - **Header bar:** Machine switcher (`73` machines + search + favorites), `Printer / Toolhead / Gantry / Just for Fun / Support Index` nav tabs, `STEP` download dialog, `More` menu (`Components CAD`, `Toolchangers`, `Sponsor`), `Sources / licenses`, `Export image`, Language picker, Theme toggle, Share/Embed.
   - **Configuration panel:** `Gantry`, `Toolhead`, `Hotend`, `Extruder`, `Bed probe` (plus dynamically injected `Mount`, `Carriage`, `Cooling`, `Board`, `Toolchanger bank`), draft diff + `Apply / Discard / Restore previous`, Save/Load JSON.
   - **Appearance panel:** Color preset, Base hex/picker, Accent hex/picker, CNC finish (black/silver), Frame finish + hex/picker, Reset, Export Color JSON, **Disco / lighting** (LED install, power, dark room, brightness, RGB/rainbow, focus mount).
   - **Inspect / Motion panel:** `X / Y / Z` sliders, `Motion demo`, `Reference pose`, `Home (Y→X)`, `Zoom to contact` (`X switch`, `Y switch`, `Z guides`, `Before switch contact`), **G-code preview panel** (`gcode-panel.js`).
   - **Display panel:** Door angle (`0–110°`), Floor grid, Transparent panels, Toolhead toggle, Belt & wiring toggle.
   - **Stage overlays:** `Perspective / Front / Top / Head` camera presets, keyboard shortcuts (`1–4`), **Watchtower by YGK3D** sponsor corner badge, **CAD line-art background**.

---

## 5. Deep Dive: Reusable Core Modules (Best Code in the Repo)

| Module (`site/viewer/`) | Size | What It Does | Reuse Value |
|---|---:|---|---|
| `v0-belts.mjs` (`circleBeltRoute`, `beltGeometry`) | 4.6 KB | Pure-math common-tangent solver between oriented pulleys (`turn = ±1`) → smooth closed GT2 belt mesh | **HIGH** — drop-in for HyperCube CoreXY upper & lower belts (`635ZZ` `Ø19 mm` OD + `20T` pulleys)! |
| `flexible.js` (`chainRoute`, `CatmullRomCurve3`) | 8.4 KB | Dynamic PTFE/wiring tube + length-conserving drag chain preview | **MEDIUM** — great reference for Bowden tube & hotend harness motion |
| `appearance.js` | 6.3 KB | Role-based semantic recoloring (`base` / `accent` / `frame` / `cnc`), protected-mesh guard (never tints screws/motors/glass!), `localStorage` persistence, HEX validation | **HIGH** — matches HyperCube's real filament roles (primary, accent, frame, hardware-protected) |
| `configuration-model.js` + `configuration-draft.mjs` | 11.7 KB | Indexed variant resolver, companion-change detection, **Draft → Apply / Discard / Restore** transaction flow | **HIGH** if offering multiple curated toolhead/frame variants |
| `responsive-camera.mjs` | 1.3 KB | Keeps framing scale stable across desktop ↔ mobile panel collapse and portrait/landscape resize | **HIGH** — tiny, zero deps |
| `render-export.js` + `export-camera.mjs` | 8.3 KB | Offscreen high-res PNG render (transparent or scene background, up to `4096 px`) | **MEDIUM** — handy for shareable build cards |
| `model-loader.js` | 4.5 KB | Fetch `.glb.gz`, handle transparent browser gzip, verify SHA-256 pre- & post-decompress, progress events, `AbortSignal` | **HIGH** — production-solid static asset loader |
| `embed-contract.mjs` + `site/embed/embed.mjs` | 6.9 KB | **Click-to-load iframe shell** (`Load 3D model` button prevents booting WebGL on page load!), versioned URL contract (`v=1`), live-update disclaimer | **HIGH** — ideal if embedding the viewer inside a product/docs page |
| `step-surface-writer.mjs` + `step-surface-zero-area.mjs` + `step-surface-rebuild.mjs` | 29.1 KB | Zero-dep client-side **faceted surface STEP** writer (integer exact zero-area check, yields to main thread) | **LOW–MEDIUM** — **MIT-licensed**, useful only if you want quick surface STEP export (HyperCube Reforged already has native SolidCraft `.sc`!) |

---

## 6. License & Redistribution Audit (CRITICAL — Read Before Reusing!)

Do **NOT** treat `3d-print-rig` as a single license. There are **4 distinct license layers**:

| Layer | License | Can Reuse / Commercial? | Required Actions |
|---|---|---|---|
| **Original code, docs, layouts, & data** (Psych0h3ad) | **[`3D Print Rig License 1.1`](https://github.com/Psych0h3ad/3d-print-rig/blob/main/LICENSE)** (`SPDX: LicenseRef-3D-Print-Rig-1.1`) | **Yes — free, incl. commercial & any AI tool** (v1.1 explicitly lifts v1.0's AI/Anthropic restrictions) | Keep copyright (`Copyright (c) 2026 Psych0h3ad`), include license text, and **clearly credit 3D Print Rig by Psych0h3ad** in README / About / credits. (GitHub Sponsors request is *voluntary*.) |
| **3 STEP surface generator files** (`step-surface-writer.mjs`, `step-surface-zero-area.mjs`, `step-surface-rebuild.mjs`) | **MIT** (`site/licenses/step-surface-code-mit.txt`) | **Yes — free, incl. commercial** | Keep MIT notice + copyright (`Copyright (c) 2026 Psych0h3ad`). |
| **Vendored Three.js r180** (`vendor/` / `vendor-r180/`) | **MIT** (`THREE_LICENSE.txt`) | **Yes** | Keep Three.js MIT notice. |
| **Third-party CAD models & assets** (`docs/THIRD_PARTY_NOTICES.md`) | **Mixed per part!** (GPL-3.0 for Voron/Stealthburner/Trident/V2.4/Disco, **CC BY-NC-SA 4.0** for Xol Toolhead — **non-commercial!**, etc.) | **Per-part only!** | **NEVER blindly copy `viewer-models.zip` or third-party `.glb`s!** We don't need them anyway because HyperCube Reforged renders **our own** `.sc` → `.glb` models. |

> [!CAUTION]
> **4 unconfirmed-license sections flagged by Psych0h3ad itself** in `docs/THIRD_PARTY_NOTICES.md` (`再配布条件の明記を確認できず / 公開前に確認が必要` — redistribution terms unconfirmed):
> 1. `SIBOOR Trident JUNE / ClickyClacky・FumePack`
> 2. `SIBOOR V2.4` old kit documentation
> 3. `SIBOOR V2.4 AUG CNC` kit documentation
> 4. `Phaetus Rapido 2 HF / UHF`
>
> **Bottom line for our project:** Reuse the **code architecture & selected Psych0h3ad viewer modules** (under `3D Print Rig License 1.1` / `MIT`) + **Three.js r180** (`MIT`), and load **HyperCube Reforged's own GLB exports**. Zero unconfirmed or NC-licensed Voron/SIBOOR CAD assets enter our site!

*(Side note: `3d-print-rig` also credits `@heydamir/unslop` (CC BY 4.0) for layout design principles and `emilkowalski/skills` (MIT) for UI polish guidance — no source/media bundled from them.)*

---

## 7. Quick Reference: Why `3d-print-rig` Feels Too Complex for Us

| Feature in `3d-print-rig` | Why It Exists There | Needed for HyperCube Reforged? |
|---|---|---|
| `73` printer catalog, search, favorites, vendor/family chooser | Multi-ecosystem aggregator | **No** — 1–2 curated machines (`Reforged PK`, optional `Original HyperCube` comparison) |
| Room / furniture layout planner (`site/layout/`) | Print-farm desk planning | **No** |
| Multi-toolchanger banks (`StealthChanger`, `INDX`, `MadMax`) | Exotic high-cost builds | **No** |
| `G-code` / virtual firmware preview | Klipper macro simulator | **No** (maybe later, definitely not v1) |
| `Disco XXL` dark-room RGB animation | Visual flair | **No** |
| `V0.2 / V0.2r1` step-by-step assembly manual | Voron-specific | **No** (later, optionally for HyperCube build guide) |
| `8` languages + translation build pipeline | Global multi-vendor audience | **No** — English only v1 (keep clean string keys if Urdu/other later) |
| `Watchtower by YGK3D` sponsor badge + GA4 analytics | Their own site monetization | **No** — replace with our own brand & `3D Print Rig` credit |
| `4`-way `CNC finish / anodizing / rear enclosure / stealth skirts` | Voron customization | **No** — only filament colors (`Primary`, `Accent`, `Frame`) |
| `354` regression tests + `APPROVED_DELIVERY.json` SHA pinning | Strict multi-vendor supply chain | **Shrink** to 3–5 focused checks (GLB hash, link check, belt tangent sanity, build-volume math check) |
