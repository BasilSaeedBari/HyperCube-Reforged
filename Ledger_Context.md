# Ledger — Context & Repository Preservation Dump

**Agent Name:** **Ledger** (Git Repository Steward & Preservation Archivist)
**Dump Timestamp:** `2026-12-30T23:11:30+05:00`
**Project:** **HyperCube Reforged** — preserving and retrofitting Tech2C's HyperCube CoreXY 3D printer (core design preserved; planned small changes include printed compliant bushings replacing LM8UU/LM12LUU bearings and a low-cost DIY BLTouch-style probe).
**Workspace Root:** `D:\NextCloud\Documents\Jiddat3D\3DPrinting\HyperCubePartsRedesign`
**Remote:** `https://github.com/BasilSaeedBari/HyperCube-Reforged.git`
**Identity:** `BasilSaeedBari` / `basilsaeed54@gmail.com`

> [!IMPORTANT]
> **Purpose of this file:** Complete preservation of Ledger's memory, exact Git history, exclusion rules, file inventories, security/PII/license audits, concurrent-agent observations, engineering notes read from project docs, and restructure warnings before files are reorganized or context is compacted.
>
> **Do not edit/commit/push blindly after restructure** — read Section 3 (Active Blockers: two **>100 MB** `.step` files exist right now!) and Section 10 (Restructure Checklist) first.

---

## 1. Operating Rules & User Preferences

1. **Non-destructive Git steward role:** Do **not** design or modify CAD models, and do **not** edit, move, rename, format, or delete existing workspace files unless explicitly instructed. Never open or save anything in SolidCraft.
2. **Concurrent agents:** Other agents (`Vektor`, `Caliper`, SolidCraft sessions) actively work in this folder. Always check timestamps/sizes before and after staging (`git add -A`) and report any files created or modified mid-staging.
3. **Git hygiene:**
   - Local `core.autocrlf = false`.
   - **Never force push.** Always inspect remote (`git ls-remote`) before pushing and preserve existing remote commits if any appear.
   - Temporary, cache, backup, lock, sync, and OS files belong in `.git/info/exclude` (chosen over `.gitignore` because the initial rule allowed creating only `.git/` data inside the folder).
   - Externally downloaded reference material (`Reference/`, `Images/Builds/`, 4 McMaster-Carr STEPs) is **excluded locally** and kept on disk, noted in commit messages rather than committed.
   - Flag files >50 MB (GitHub hard-rejects >100 MB), secrets/API keys/network addresses/PII (including in photos & printer profiles), and third-party/license obligations.
4. **Identity:** Never invent a Git name or email. Confirmed: `BasilSaeedBari` / `basilsaeed54@gmail.com`.
5. **Environment notes:**
   - OS: Windows, shell: Windows PowerShell 5.1 (no `&&`/`||` chaining, no POSIX flags like `head -n`/`rm -rf`).
   - Workspace sits inside **NextCloud** (`Archive, ReparsePoint` attribute on synced files; freshly written files appear as `Archive` only until synced).
   - `python` resolves to `C:\Users\Basil Saeed Bari\AppData\Local\Microsoft\WindowsApps\python.exe` (PowerShell + .NET `System.IO.Compression.ZipFile` / `System.Drawing` worked cleanly for read-only inspection).
   - Git version: `2.54.0.windows.1`.

---

## 2. Git Configuration & Exact Repository State (`2026-12-30 23:11+05:00`)

### Config
- **System (`C:/Program Files/Git/etc/gitconfig`):**
  - `core.autocrlf = true` (overridden locally to `false`)
  - `credential.helper = manager`
- **Global (`C:/Users/Basil Saeed Bari/AppData/Roaming/SPB_Data/.gitconfig`):**
  - `user.name = BasilSaeedBari`
  - `user.email = basilsaeed54@gmail.com`
- **Local (`.git/config`):**
  - `core.repositoryformatversion = 0`
  - `core.ignorecase = true` *(important on Windows during file renames/restructuring!)*
  - `core.autocrlf = false`
  - `user.name = BasilSaeedBari`
  - `user.email = basilsaeed54@gmail.com`
  - `remote.origin.url = https://github.com/BasilSaeedBari/HyperCube-Reforged.git`
  - `remote.origin.fetch = +refs/heads/*:refs/remotes/origin/*`
  - `branch.main.remote = origin`
  - `branch.main.merge = refs/heads/main`

### Branch, Remote & Sizes
- **Current branch:** `main` tracking `origin/main`
- **Remote HEAD (`git ls-remote --heads --tags origin`):** `90458176dd40e127d7cd0400e9f81058274a1a8c` (`refs/heads/main`, no tags)
- **`.git/` size:** `146.35 MB` (`153,454,528 B`)
- **Workspace size (excl. `.git/`):** `352` files, `497.07 MB` (`521,220,900 B`) *(Note: jumped sharply from ~183 MB due to two new >130 MB `.step` exports in `CAD_Assembly/`!)*

### Verbatim `.git/info/exclude`
```gitignore
# Temporary, backup, lock, cache, sync, and OS files
*.bak
*.lock
*.~*
*.tmp
*.swp
*.part
*sync-conflict*
__pycache__/
*.pyc
.DS_Store
Thumbs.db
desktop.ini

# Excluded externally downloaded reference material / vendor CAD (kept locally)
/Reference/
/Images/Builds/
/CAD/3693N11_High-Strength Gt Timing Belt Idler Pulley.STEP
/CAD/4481N77_Steel Ball Bearing.STEP
/CAD/6485K23_Ball Rotary and Linear Bearing.STEP
/CAD/6627T67_Stepper Motor.STEP
```

> [!WARNING]
> **If the folder is restructured:** The path-specific rules at the bottom of `.git/info/exclude` (`/Reference/`, `/Images/Builds/`, `/CAD/3693N11_...STEP`, etc.) **will break** if those folders/files are moved or renamed! Update `.git/info/exclude` (or convert to a tracked `.gitignore`) **before** running `git add -A` after any restructure.

### Complete Commit History (3 commits on `main`)

#### 1. `44c6e6532d09743296f96bba3d2da6ee94ae86fe` (`44c6e65`)
- **Author:** `BasilSaeedBari <basilsaeed54@gmail.com>`
- **Date:** `2026-12-30T08:23:11+05:00`
- **Subject:** `Initial snapshot of HyperCube Reforged (WIP CAD_Assembly)`
- **Stats:** `295` files created (`157.88 MB` working tree, `1,051,544 insertions(+)`; `.git/` was `101.68 MB`).
- **Push:** Initial push `[new branch] main -> main` (`PUSH_EXIT=0`, remote confirmed empty beforehand).
- **Summary of body:** Captured baseline Tech2C HyperCube files (`Original/` 29, `Images/Original/` 52), `Images/MyOwn/` (10), `CAD/` non-McMaster (12), `Inspiration/` MIT compliant-bushing files (23), `Documentation/` (93), root Z-carriage redesign + fit-test `.sc` (4), `stl/` (2), `3mf/` (8), `gcode/` (2), `Printed/` (5), and WIP `CAD_Assembly/` (55: `HyperCube_AsBuilt.sc` saved `08:21:35` at `21,864,998 B`, 24 `printed_parts/*.sc` incl. `Dual_bushing_holder.sc` from `08:11:34`, 17 `vitamins/*.sc`, 13 `01_*`–`03_*` screenshots). Explicitly documented exclusions (`*.bak`, `*.lock`, `Reference/play-complete.sc` [`"license": "not decided yet"`], `Images/Builds/`, 4 McMaster-Carr STEPs) and GPL v3 binary notice for `Original/firmware.bin`.

#### 2. `82472037531ac5dd3d368c8f75b31b5eb9f69124` (`8247203`)
- **Author:** `BasilSaeedBari <basilsaeed54@gmail.com>`
- **Date:** `2026-12-30T08:59:05+05:00`
- **Subject:** `Add WIP X-carriage, hotend, travel, and parametric screenshots (04_*)`
- **Stats:** `11` new PNGs (~`2.45 MB` / `2,563,898 B`). No `.sc` changed on disk since `44c6e65` (`HyperCube_AsBuilt.sc` already held the `08:21:35` hotend save).
- **Files:** `04_param_340_top.png`, `04_param_420_top.png`, `04_travel_x_left.png`, `04_travel_x_right.png`, `04_travel_y_front.png`, `04_travel_y_rear.png`, `04_x_carriage_front.png`, `04_x_carriage_hotend_closeup.png`, `04_x_carriage_rear_beltclamps.png`, `04_x_carriage_side.png` (refreshed `08:54:26` from `129,667 B` → `203,866 B`), `04_x_carriage_top.png`.
- **Push:** `44c6e65..8247203 main -> main`.

#### 3. `90458176dd40e127d7cd0400e9f81058274a1a8c` (`9045817`)
- **Author:** `BasilSaeedBari <basilsaeed54@gmail.com>`
- **Date:** `2026-12-30T09:30:37+05:00`
- **Subject:** `Update full as-built assembly (PSU, LCD, RAMPS, extruder) and fit-test rings`
- **Stats:** `14` files (`4` modified, `10` added); `.git/` grew `101.68 MB` → `146.35 MB`; push took `2m45s`.
- **Modified (4):**
  - `CAD_Assembly/HyperCube_AsBuilt.sc` (`21,864,998` → `40,056,220 B`, saved `09:14:37`)
  - `CAD_Assembly/printed_parts/RepRapDiscount_LCD_mount.sc` (`249,653` → `247,843 B`, saved `09:05:39`)
  - `CAD_Assembly/vitamins/mk8_extruder_APPROX.sc` (`40,219` → `43,534 B`, saved `09:05:37`)
  - `HyperCube_Z_Bushing_Fit_Test_Ring.sc` (`248,767` → `198,286 B`, saved `09:01:11`)
- **Added (10):**
  - `3mf/Fit_Test_Ring_52_55mm.3mf` (`358,157 B`, metadata secret-check clean)
  - `stl/fit_test/Fit_Test_Ring_10mm_bore_12.52mm.stl` (`750,484 B`)
  - `stl/fit_test/Fit_Test_Ring_10mm_bore_12.55mm.stl` (`652,684 B`)
  - `CAD_Assembly/screenshots/04_nozzle_reach_vs_bed_top.png` (`303,014 B`)
  - `CAD_Assembly/screenshots/05_extruder_ramps_rear_closeup.png` (`208,196 B`)
  - `CAD_Assembly/screenshots/05_extruder_ramps_side_closeup.png` (`256,849 B`)
  - `CAD_Assembly/screenshots/05_full_iso_front_right.png` (`1,957,131 B`)
  - `CAD_Assembly/screenshots/05_full_iso_rear_right.png` (`1,986,723 B`)
  - `CAD_Assembly/screenshots/05_lcd_front_closeup.png` (`1,089,518 B`)
  - `CAD_Assembly/screenshots/05_psu_left_closeup.png` (`703,163 B`)
- **Push:** `8247203..9045817 main -> main`.

---

## 3. Uncommitted State Right Now (`2026-12-30 23:11+05:00`) & Active Blockers

> [!CAUTION]
> **Two files exceed GitHub's 100 MB HARD FILE-SIZE LIMIT right now:**
> - `CAD_Assembly/HyperCube_AsBuilt.step` — **`136.29 MB` (`142,915,658 B`)**, modified `22:58:11`
> - `CAD_Assembly/HyperCube_Redesigned_Z_Bushing.step` — **`131.19 MB` (`137,561,848 B`)**, modified `22:58:18`
>
> **Do NOT commit/push these two files directly to regular Git** — GitHub rejects files >100 MB. Options: exclude them in `.git/info/exclude` / `.gitignore` and attach to GitHub Releases, or track `*.step` exports (or specifically those two) with **Git LFS**. Also `CAD_Assembly/HyperCube_AsBuilt.sc` is now **`38.32 MB` (`40,176,206 B`)** (under 50 MB warning, watch growth across revisions).

### Uncommitted Changes Since `9045817` (NOT staged, NOT pushed)
- **Modified tracked (3):**
  - `CAD_Assembly/HyperCube_AsBuilt.sc` — `40,176,206 B` (`38.32 MB`, `22:57:35`)
  - `HyperCube_Z_Carriage_Printed_Bushing.sc` — `207,585 B` (`22:54:37`)
  - `HyperCube_Z_Carriage_Printed_Bushing.step` — `275,592 B` (`22:54:36`)
- **Untracked (20 in `git status` + `Caliper_Context.md` spotted immediately afterward):**
  - `3mf/Z_Carriage_12mm_L45_bore_50mm.3mf` — `236,773 B` (`22:57:35`)
  - `stl/HyperCube_Z_Carriage_12mm_L45_bore_12.50mm.stl` — `950,284 B` (`22:54:36`)
  - `CAD_Assembly/HyperCube_AsBuilt.step` — `142,915,658 B` (`136.29 MB`, `22:58:11`) **>100 MB!**
  - `CAD_Assembly/HyperCube_Redesigned_Z_Bushing.step` — `137,561,848 B` (`131.19 MB`, `22:58:18`) **>100 MB!**
  - `CAD_Assembly/README_APPROX_AND_OPEN.md` — `15,987 B` (`23:00:46`)
  - `CAD_Assembly/printed_parts/Z_Endstop_Holder_APPROX.sc` — `102,408 B` (`20:35:21`)
  - `CAD_Assembly/vitamins/m3x10_shcs.sc` — `15,936 B` (`21:02:06`)
  - `CAD_Assembly/vitamins/m3x16_shcs.sc` — `14,278 B` (`21:02:07`)
  - `CAD_Assembly/vitamins/m3x30_shcs.sc` — `12,689 B` (`20:37:06`)
  - `CAD_Assembly/vitamins/m5x8_shcs.sc` — `18,322 B` (`21:02:08`)
  - `CAD_Assembly/vitamins/m5x10_shcs.sc` — `17,480 B` (`20:37:02`)
  - `CAD_Assembly/vitamins/microswitch_submini_APPROX.sc` — `37,169 B` (`20:33:55`)
  - `CAD_Assembly/screenshots/06_z_endstop_ramps_closeup.png` — `729,596 B` (`22:59:32`)
  - `CAD_Assembly/screenshots/06_final_iso_front_right.png` — `2,010,923 B` (`22:59:39`)
  - `CAD_Assembly/screenshots/06_final_iso_rear_right.png` — `1,972,065 B` (`22:59:46`)
  - `CAD_Assembly/screenshots/06_final_redesigned_z_iso.png` — `1,970,252 B` (`23:00:13`)
  - `CAD_Assembly/screenshots/07_step_asbuilt_verify.png` — `1,942,902 B` (`23:00:18`)
  - `CAD_Assembly/screenshots/07_step_redesign_verify.png` — `1,942,188 B` (`23:00:23`)
  - `Documentation/cad/sources/enstopmicroswitch12mm.scad` — `9,169 B` (`20:29:05`) *(note typo in filename: `enstop`, check origin/license before committing!)*
  - `Vektor_Context.md` — `28,741 B` (`23:06:46`)
  - `Caliper_Context.md` — appeared between `git status` and `Get-ChildItem` at `23:11` (other agent writing concurrently!)
  - `Ledger_Context.md` — this file.
- **Currently ignored files (8 entries):**
  - 4 McMaster-Carr STEPs in `CAD/`
  - `Reference/`
  - `Images/Builds/`
  - `HyperCube_Z_Bushing_Fit_Test_Ring.sc.bak`
  - `HyperCube_Z_Carriage_Printed_Bushing.sc.bak`
  *(Note: the 5 other `.bak` files that existed at `09:30` — `HyperCube_AsBuilt.sc.bak`, `Bed_Corner_Bracket_M4.sc.bak`, `RepRapDiscount_LCD_mount.sc.bak`, `mk8_extruder_APPROX.sc.bak`, `nema17_40mm.sc.bak` — have since been cleaned up/removed externally. No `.lock` file is present right now.)*
- **Files >= 5 MB across entire workspace right now:**
  - `136.29 MB` — `CAD_Assembly/HyperCube_AsBuilt.step` *(untracked, >100 MB!)*
  - `131.19 MB` — `CAD_Assembly/HyperCube_Redesigned_Z_Bushing.step` *(untracked, >100 MB!)*
  - `38.32 MB` — `CAD_Assembly/HyperCube_AsBuilt.sc` *(tracked, modified)*
  - `15.36 MB` — `Reference/play-complete.sc` *(ignored)*
  - `14.17 MB` — `CAD/RAMPs14.stp` *(tracked)*
  - `13.52 MB` — `CAD/6627T67_Stepper Motor.STEP` *(ignored)*
  - `5.67 MB` — `Images/Original/sensor.png` *(tracked)*
  - `5.13 MB` — `Printed/HyperCube_Z_Carriage_12mm_bore_12.20mm_PLA_2h5m.gcode` *(tracked)*

---

## 4. Initial Baseline Inventory (`2026-12-30 08:14`, Pre-`git init`)

Before any commits or evening work: **`314` files, `196.81 MB` (`206,371,496 B`)**.

### By Top Folder (initial baseline)
| Folder | Files | Size (MB) | Notes |
| --- | ---: | ---: | --- |
| `<root>` | 5 | 1.27 | 4 non-bak (1.11 MB) + `HyperCube_Z_Carriage_Printed_Bushing.sc.bak` |
| `3mf/` | 8 | 2.49 | Fit-test rings + Z-carriage plates (`12.20`–`12.48 mm`) |
| `CAD/` | 16 | 36.95 | 4 McMaster STEPs (15.81 MB, excluded) + 12 other (21.14 MB, committed) |
| `CAD_Assembly/` | 59 | 49.73 | 1 `.sc` + 24 `printed_parts` (14.66 MB) + 17 `vitamins` (4.41 MB) + 13 `screenshots` (3.10 MB) + 3 `.bak` + 1 `.lock` |
| `Documentation/` | 93 | 13.77 | 7 root (0.14) + `cad` 2 (3.60) + `cad/sources` 7 (1.47) + `data` 7 (0.25) + `Parts` 28 (0.08) + `renders` 33 (8.06) + `scripts` 9 (0.18) |
| `gcode/` | 2 | 4.14 | `Fit_Test_Ring_30_35` & `Fit_Test_Ring_36_38mm` |
| `Images/` | 71 | 34.68 | `MyOwn` 10 (9.86 MB) + `Original` 52 (23.92 MB) + `Builds` 9 (0.90 MB, excluded) |
| `Inspiration/` | 23 | 16.30 | MIT `.scad` + `.sc` + `.step` + 7 renders + 13 STLs |
| `Original/` | 29 | 7.89 | 27 Tech2C STLs + `Configuration.h` + `firmware.bin` |
| `Printed/` | 5 | 13.08 | `.orca_printer` + `12.20mm` `.gcode` (5.13 MB) + 3 bushing JPEGs |
| `Reference/` | 1 | 15.36 | `play-complete.sc` (excluded) |
| `stl/` | 2 | 1.15 | `HyperCube_Z_Carriage_12mm_L45_bore_12.48mm.stl` + `fit_test/Fit_Test_Ring_preview.png` |

### By Extension (initial baseline)
`.sc` (51, 52.75 MB), `.png` (83, 25.00 MB), `.stl` (49, 24.99 MB), `.step` (12, 22.43 MB), `.jpeg` (22, 18.70 MB), `.stp` (1, 14.17 MB), `.bak` (4, 14.05 MB), `.jpg` (24, 11.52 MB), `.gcode` (3, 9.27 MB), `.3mf` (8, 2.49 MB), `.glb` (1, 0.55 MB), `.json` (7, 0.25 MB), `.py` (9, 0.18 MB), `.bin` (1, 0.15 MB), `.md` (33, 0.10 MB), `.yaml` (1, 0.10 MB), `.h` (1, 0.08 MB), `.scad` (1, 0.02 MB), `.csv` (1, 0.01 MB), `.orca_printer` (1, 4,395 B), `.lock` (1, 215 B).

### Verified Byte-Identical Duplicates (SHA-256)
- `CAD/GT2.sc` == `CAD_Assembly/vitamins/gt2_20t_pulley.sc` (`570,957 B`) — `True`
- `CAD/lm8uu.sc` == `CAD_Assembly/vitamins/lm8uu.sc` (`36,337 B`) — `True`
- `CAD/RAMPs14.sc` == `CAD_Assembly/vitamins/ramps14.sc` (`3,220,712 B`) — `True`
  *(Total exact duplicates inside `CAD_Assembly/vitamins/` = `3.65 MB` / `3,828,006 B`.)*
- `CAD/2020-extrusion-corner-bracket-guides-rotated_M4.stl` == `Documentation/cad/sources/2020-extrusion-corner-bracket-guides-rotated_M4.stl` (`20,184 B`) — `True`
- At `08:14`, `CAD_Assembly/HyperCube_AsBuilt.sc.bak` was identical to `.sc` (`14,335,426 B`), while the other 3 `.bak` files differed from live:
  - `HyperCube_Z_Carriage_Printed_Bushing.sc` (`206,986 B`) vs `.bak` (`162,212 B`) — `identical=False`
  - `CAD_Assembly/printed_parts/Bed_Corner_Bracket_M4.sc` (`111,698 B`) vs `.bak` (`139,189 B`) — `identical=False`
  - `CAD_Assembly/vitamins/nema17_40mm.sc` (`97,241 B`) vs `.bak` (`97,244 B`) — `identical=False`

### `CAD_Assembly/printed_parts/` Provenance (initial 24 `.sc` files)
- **Matches `Original/<name>.stl` (17):** `Bed_Support_v1.1`, `Dual_bushing_holder` (modified `08:11:34` to `331,495 B`), `E3D_clamp`, `E3D_mount_v1.1`, `X_Carriage_beltclamp`, `X_Carriage_v1.2`, `XY_Clamp_v1.1`, `XY_Idler`, `XY_Motor_left`, `XY_Motor_right`, `Y_Shaft_Clamp`, `Y_Shaft_Clamp_Left_Motor`, `Z_Carriage_clamp_v1.1`, `Z_Carriage_v1.1`, `Z_Motor_v1.1`, `Z_nut_mount_v1.1`, `Z_Shaft_Clamp_v1.2`.
- **Matches `Documentation/cad/sources/<name>.stl` (5):** `2020_Extruder_Motor_Mount`, `3-way-2020`, `EndStopNano_8mm`, `RAMPS_mount`, `XY_Joiner_8mm_v1.1` (note `XY_Joiner_8mm_v1.1.stl` created `2026-12-30 00:15:01`, `.sc` at `00:15:58`).
- **Neither exact filename (2):** `Bed_Corner_Bracket_M4.sc` (likely from `2020-extrusion-corner-bracket-guides-rotated_M4.stl`), `RepRapDiscount_LCD_mount.sc` (likely from `RepRapDiscount_Smart_Controller_mount.stl`; updated at `09:05:39`).
- **Added later (evening):** `Z_Endstop_Holder_APPROX.sc` (`20:35:21`).

---

## 5. Security, Secrets, PII, Printer Profiles & Photo Audit

### Text Files Scan (all 53 initial text files: 33 `.md`, 7 `.json`, 9 `.py`, 1 `.yaml`, 1 `.csv`, 1 `.h`, 1 `.scad`)
- **Passwords / API keys / tokens / Wi-Fi / SSIDs / OctoPrint/Moonraker creds:** `0` matches.
- **IP addresses:** `0` matches.
- **Localhost / `.local` / private IPs / MAC addresses:** `0` matches.
- **Emails:** `0` matches.
- **URLs (`51` matches):** All inside `Original/Configuration.h` — standard Marlin/GPL/RepRap/Thingiverse/YouTube/GitHub/AliExpress/wiki documentation URLs (none private or network-specific).
- **Hardcoded local paths / Windows username (`10` matches):**
  - All 9 `Documentation/scripts/*.py` hardcode `ROOT = r"d:\NextCloud\Documents\Jiddat3D\3DPrinting\HyperCubePartsRedesign"`.
  - **`Documentation/scripts/measure_slices_exact.py:200`:** hardcodes `sheets_dir = r"C:\Users\Basil Saeed Bari\.gemini\antigravity\brain\70bb9a80-5856-4bbd-aac8-85bb5c3c7184\scratch"` (**exposes Windows username & conversation UUID — already published in `44c6e65`!**).

### Printer Profile (`Printed/HyperCube 0.4 nozzle.orca_printer`, zip archive, 4,395 B)
- Entries: `printer/HyperCube 0.4 nozzle.json` (9,911 B), `filament/Generic PLA -V1.json` (706 B), `process/0.20mm Standard @MyMarlin - Copy.json` (1,387 B), `bundle_structure.json` (369 B).
- **Creds/Network:** Safe — `host_type: "octoprint"`, `bbl_use_printhost: "0"`, `printhost_authorization_type: "key"`, `printhost_ssl_ignore_revoke: "0"`, `flashforge_serial_number: ""`. No IP, hostname, or API key.
- Contains random UUID in `bundle_structure.json`: `bundle_id = "626ecdd5-dcba-453d-b4e7-57a08b17d791_HyperCube 0.4 nozzle_20261228215711"`.
- Start/end gcode: standard Marlin (`G28`, prime line inside 200 mm bed, `M84 X Y E` keeping Z locked).

### `.3mf` Metadata Audit
- All 8 initial `.3mf` files (`Fit_Test_Ring*.3mf`, `HyperCube_Z_Carriage_12mm_bore_12.20mm.3mf`, `ZCarriage_12mm_L45_{45mm,.48mm}.3mf`, `Z_Carriage_12mm_L45_bore_48mm.3mf`): No secrets/IPs/API keys/serials (`bbl_use_printhost: "0"`, `flashforge_serial_number: ""`). Embeds user's other printer preset names: `Cbot CN-1 0.4 nozzle`, `White PLA @Cbot CN-1 0.4 nozzle V2`/`V3`, `Pink PLA @Cbot CN-1 0.4 nozzle V2`, `@Cbot CN-1 0.4 nozzle V16 - Bearing`, `0.20mm Standard @Creality Ender3V2`.
- `3mf/Fit_Test_Ring_52_55mm.3mf` (added in `9045817`): Checked before commit, `0` secret/PII hits.
- `3mf/Z_Carriage_12mm_L45_bore_50mm.3mf` (untracked right now): **NOT yet checked.**

### `.gcode` Audit (3 files)
- `gcode/Fit_Test_Ring_30_35_PLA_40m12s.gcode` (`2,164,200 B`), `gcode/Fit_Test_Ring_36_38mm_PLA_39m56s.gcode` (`2,175,752 B`), `Printed/HyperCube_Z_Carriage_12mm_bore_12.20mm_PLA_2h5m.gcode` (`5,382,444 B`).
- Generated by `OrcaSlicer 2.5.5`; headers/footers contain only timestamps, extrusion widths, filament density/usage/cost (`36.26`, `36.30`, `134.52`). Zero host/IP/user/key fields.

### Lock File Content (observed at `08:14`, later removed)
```json
{
  "host": "DESKTOP-30MMI0P",
  "user": "Basil Saeed Bari",
  "app": "0.76.0",
  "pid": 17648,
  "opened": 1798599859,
  "refreshed": 1798600395,
  "process_started": 1798568141,
  "process_exe": "solidcraft.exe"
}
```
Excluded via `*.lock` and `*.~*`.

### Image EXIF & Visual Review
- **EXIF across 129 initial images (`.jpg`, `.jpeg`, `.png`):** `0` personal/GPS/camera EXIF tags. Only `33` PNGs had metadata — all `Documentation/renders/**/*.png` with `Software=Matplotlib version3.11.2, https://matplotlib.org/`.
- **Visual inspection (all 22 WhatsApp JPEGs + 1 YouTube snap + 2 `CAD_Assembly` screenshots):**
  - `Printed/` (3 JPEGs): Close-up fingertips holding white printed compliant-bushing Z carriages; no identifying info.
  - `Images/MyOwn/` (10 JPEGs): User's physical printer (olive-green Tech2C parts, white corner brackets, pink extruder & RAMPS mounts, green upper / black lower GT2 belts, zip-tied `Z-001` LM12LUU). **Flagged:** `9.29.15 PM.jpeg`, `9.29.15 PM (1).jpeg`, `9.29.16 PM.jpeg`, `9.29.16 PM (1).jpeg` show a partially out-of-focus **whiteboard** behind the printer with handwritten engineering/course notes & sketches, plus desk/lamp. No faces, addresses, or labels spotted. *(Already published in `44c6e65`.)*
  - `Images/Builds/` (9 JPEGs, **excluded**): Third-party community HyperCube builds photographed inside other people's rooms/homes (one has video duration overlay `0:43`; yellow/black, blue/silver, red/silver, orange/silver, purple/blue builds).
  - `Images/Original/vlcsnap-2016-08-26-20h36m51s134.jpg`: YouTube frame from Tech2C (`"New 3D Printer / Build Log #6"`).
  - `CAD_Assembly/screenshots/02_z_carriage_redesign_closeup.png` & `03_xy_gantry_iso.png`: Clean SolidCraft renders of frame, bed, Z-carriage redesign (blue), XY gantry (green/white).

---

## 6. Third-Party Files, STEP Headers & License Audit

| Path / Group | Files / Size | Committed? | Author / Header / License Finding |
| --- | --- | --- | --- |
| `Reference/play-complete.sc` | 1 / 15.36 MB | **Excluded** | Printrbot Play (`solidcraft/102`, `doc.json` 2.29 MB). Internal field explicitly states **`"license": "not decided yet"`**. |
| `CAD/3693N11_High-Strength Gt Timing Belt Idler Pulley.STEP` | 1 / 0.58 MB | **Excluded** | AP214, SolidWorks 2024, `'McMaster Carr Supply'`, `2026-11-06`. McMaster terms restrict redistribution. |
| `CAD/4481N77_Steel Ball Bearing.STEP` | 1 / 0.40 MB | **Excluded** | AP214, SolidWorks 2024, `'McMaster Carr Supply'`, `2026-11-04`. (Unflanged 623ZZ; conflicts with F623ZZ BOM.) |
| `CAD/6485K23_Ball Rotary and Linear Bearing.STEP` | 1 / 1.31 MB | **Excluded** | AP214, SolidWorks 2024, `'McMaster Carr Supply'`, `2026-11-06`. |
| `CAD/6627T67_Stepper Motor.STEP` | 1 / 13.52 MB | **Excluded** | AP214, SolidWorks 2024, `'McMaster Carr Supply'`, `2026-11-07`. **Units: inches** (trap!). |
| `Images/Builds/` | 9 / 0.90 MB | **Excluded** | Third-party community HyperCube build photos; no license/attribution. |
| `CAD/4020fan.STEP` | 1 / 97 KB | Committed | AP214, SolidWorks 2017, author `'Andrius'`, `2019-06-01`; no license. |
| `CAD/LeadScrew 8mm x 2mmPitch.STEP` & `LeadScrew Nut...STEP` | 2 / 2.76 MB | Committed | AP214, SolidWorks 2016, blank author, `2016-11-12`; no license. |
| `CAD/LM8UU.STEP` | 1 / 71 KB | Committed | AP203, SolidWorks 2016, blank author, `2022-05-13`; no license. |
| `CAD/nema17_motor_40mm.step` | 1 / 114 KB | Committed | ST-DEVELOPER v20.1 / Autodesk Translation Framework, blank author, `2025-07-12`; no license. |
| `CAD/RAMPs14.stp` | 1 / 14.17 MB | Committed | AP214, internal name `'RepRap.stp'`, Spatial InterOp 3D, `2023-07-30`; **units: meters** (trap!); no license. |
| `CAD/{625ZZ Bearing v10,Acople Flexible,GT2,lm8uu,RAMPs14}.sc` | 5 / 3.92 MB | Committed | No author/license in `document.json` (`Acople Flexible.sc` references SolidWorks material `6063-O`; `GT2.sc` has `20T/16T/64T/80T` + idlers). |
| `CAD/2020-extrusion-corner-bracket-guides-rotated_M4.stl` | 1 / 20 KB | Committed | No license; byte-identical copy also in `Documentation/cad/sources/`. |
| `Original/*.stl` (27 STLs) | 27 / 7.66 MB | Committed | Tech2C HyperCube STLs; **no license file in folder** (commonly CC BY-NC on Thingiverse — verify before commercial use!). |
| `Original/Configuration.h` | 1 / 81 KB | Committed | **GPL v3** (`Copyright (c) 2019 MarlinFirmware`, `Camiel Gubbels / Erik van der Zalm`), `#define STRING_CONFIG_H_AUTHOR "Tech2C"`. |
| `Original/firmware.bin` | 1 / 162 KB | Committed | Compiled Marlin binary. **GPL v3 requires accompanying complete source code (or written offer)** when redistributing; commit message noted source not bundled here. |
| `Images/Original/` | 52 / 23.92 MB | Committed | Tech2C Thingiverse photos/renders + YouTube `"Build Log #6"` snap; no license file. |
| `Documentation/cad/sources/` | 7 / 1.47 MB | Committed | User-supplied community STLs (`3-way-2020`, `2020_Extruder_Motor_Mount`, `RAMPS_mount`, `RepRapDiscount_Smart_Controller_mount`, `EndStopNano_8mm`, M4 corner bracket, `XY_Joiner_8mm_v1.1`); no licenses. *(New untracked `enstopmicroswitch12mm.scad` not yet inspected for license!)* |
| `CAD_Assembly/printed_parts/` & `vitamins/` | 41 initial | Committed | Derived/imported from `Original/`, `cad/sources/`, and `CAD/`; inherit upstream license obligations. |
| `Inspiration/jxy1_scs_compliant_bushing.scad` (+ folder) | 23 / 16.30 MB | Committed | Explicitly **`License: MIT (Clean-room implementation for JXY1-300 CoreXY 3D Printer)`** (keep MIT notice; `jxy1_scs_printed_bearing_v1.{sc,step}`, renders, STLs assumed same origin, dated Dec 15–20). |
| `Documentation/cad/hypercube_as_built.step` | 1 / 3.05 MB | Committed | Exported by `build123d` / Open CASCADE STEP processor 8.0 (`2026-12-29T23:09:43`, author `'Author'`). |
| `HyperCube_Z_Carriage_Printed_Bushing.step` | 1 / 275 KB | Tracked (mod.) | Exported by SolidCraft AP242, blank author. |

---

## 7. Engineering & Documentation Knowledge Captured (From Files Read)

### Project Coordinate System & Tags (`Documentation/README.md`)
- Origin `[0, 0, 0]` = outer bottom front-left corner of 2020 frame (`+X` right, `+Y` rear/Z-rods/leadscrew/XY-idlers, `+Z` up).
- Source tags: `CAD`, `STL`, `DIM`, `STD`, `EST`, `UNKNOWN`.

### Frame & Print Settings (`Documentation/Assembly.md`, `BOM.csv`)
- **Envelope (`DIM`, user-supplied HyperCube BOM `X200 × Y200 × Z155`):** `340 × 343 × 350 mm` outer (`300 × 303 × 310 mm` inner).
- **2020 T-slot cut list:** `4×340 mm` (X), `4×303 mm` (Y), `4×350 mm` (Z columns), `2×285 mm` (bed sides), `1×135 mm` (bed rear cross-member → `155.00 mm` Z-rod spacing). Note `OpenQuestions.md` still flags `bed_side_l = 265` vs `285 mm` / `343` vs `340 mm` to measure physically.
- **Recommended print settings:** 3 perimeters, 3 top/bottom, `0.2 mm` layer height, `50%` infill, no supports.
- **Part quantities:** Print 1 of each `Original/` part except: `2× Z_Carriage_v1.1`, `4× Z_Carriage_Clamp_v1.1`, `4× Z_Shaft_Clamp_v1.2`, `2× XY_Clamp_v1.1`, `2× XY_Joiner_v1.1`, `2× XY_Idler`, `3× Y_Shaft_Clamp`, `4× Bed_Support_v1.1`, `2× Dual_Bushing_Holder`.

### Key Subassembly Facts & Conflicts
- **Z-Carriage Drop-in Redesign (`Z-001` → `Z-003`):**
  - `rod_offset`: `12.00 mm` vs `12.00 mm` (Δ `0.00`)
  - M5 mount pitch: `32.00 mm` vs `32.00 mm` (Δ `0.00`)
  - Flange thickness: `5.00 mm` vs `5.00 mm` (Δ `0.00`)
  - M5 hole dia: `5.30 mm` → `5.40 mm` (teardrop)
  - Axial length: `63.00 mm` → `45.00 mm` (`-18.00 mm`)
  - Replaces `1× LM12LUU` (`12×21×57 mm`) + `2× Z-002` clamps (currently zip-tied on user's printer!) with 12-tooth compliant bushing. Bore progression observed in filenames: `12.20` → `12.45` → `12.48` → `12.50 mm` (fit-test rings: `12.10`–`12.55 mm`).
- **Z-axis datum:** `Z-004` (`Z_Motor_v1.1`) leadscrew = `22.50 mm` from rear inner face; `Z-006` (`Z_Shaft_Clamp_v1.2`) rod center = `23.75 mm` (`1.25 mm` intentional offset, `12.30 mm` bore). `Z-005` (`Z_nut_mount_v1.1`) offset = `16.00 mm` (T8 brass nut `22.00` OD / `10.20` barrel / `16.00` BCD).
- **XY Gantry & Belt Planes (`WARN`):**
  - Y rods: `2 × Ø8 × 300 mm` (`Y_Shaft_Clamp` bore `8.20 mm`; `XY-007` left-motor clamp has extended `29.75 mm` pitch vs `22.50 mm`). Y bearings: `LM8LUU` (`8×15×45 mm`, whereas `CAD/LM8UU.*` are `24 mm` short!).
  - X rods: user confirmed `8 mm` OD (whereas `XY_Joiner_v1.1` bore is `10.30 mm` and `Dual_bushing_holder` is `15.00` OD / `12.30` ID for `10×12×20 mm` bushings — note `XY_Joiner_8mm_v1.1.{stl,sc}` addresses this!). Vertical X-rod pitch `51.50 mm` (`±25.75 mm`).
  - **Belt gap `1.00 mm` delta:** `XY-003` (`XY_Idler`) slot centers = `9.50` & `23.50 mm` (**`14.00 mm`** gap); `XY-004` (`XY_Joiner_v1.1`) idler axles = `18.75` & `31.75 mm` (**`13.00 mm`** gap). Upper belt = **GREEN**, lower belt = **BLACK**.
  - Motor pulley: 20T GT2, `2 mm` pitch, `6 mm` belt, `PD = 12.73 mm`, `5 mm` bore (`CAD/GT2.sc` has `grub_d=4 mm` — verify M3 vs M4).
  - Bearing conflict: `BOM` / photos use flanged `F623ZZ` (`3×10×4 mm`); excluded McMaster `4481N77` was unflanged `623ZZ`.
- **Leadscrew:** `T8` (`8 mm` OD, `2 mm` pitch, `4` starts = **`8 mm/rev` lead**), matches `Configuration.h` `400 steps/mm`. Length `UNKNOWN` (BOM est. `300 mm`).
- **Hotend & Extruder:** Installed: `HE-001` (`E3D_mount_v1.1`) + `HE-002` (`E3D_clamp`) + E3D V6 + heatsink fan (verify 4020 vs 3010) + 5015 blower. Not installed: `HE-003` (inductive probe mount), `HE-004` (fan duct). Extruder: pink `2020_Extruder_Motor_Mount.stl` + Creality MK8 Metal Extruder.
- **Electronics Conflict:** Physical printer has **RAMPS 1.4/1.6 + Arduino Mega + 4× A4988 + red RepRapDiscount LCD2004 + Mean Well SE-450-12 PSU** (`225×124×50 mm`, 450W 12V 37.5A); `Original/Configuration.h` instead says `BOARD_BIGTREE_SKR_V1_3` (with `X_BED_SIZE 200`, `Y_BED_SIZE 195`, `NOZZLE_TO_PROBE_OFFSET { 25, 8, 0 }`, commented `MACHINE_UUID`).
- **Verification checks (`Documentation/Verification.md`):**
  - 27/28 STLs watertight — **FAIL:** `Original/Bowden_Motor_v1.1.stl` (`watertight = False`).
  - `XY-001` (`20.88 cm³`) and `XY-002` (`21.77 cm³`) are distinct non-mirror STLs.
  - `Z-001` has `0.25 mm` clamp-hole asymmetry (`-72.75` vs `-43.50` around `-58.00`).
  - Reconciled active fasteners: `M3x10`: 22, `M3x12`: 12, `M3x16`: 25, `M3x20`: 4, `M3x25`: 4, `M3x30`: 5, `M3x40`: 2, `M4x20`: 1, `M5x10`: 37; `M3 Nyloc`: 6, `M3 hex nut`: 48 (exceeds BOM 35!), `M3 wing/thumb nut`: 4, `M4 hex nut`: 1, `M5 T-nut`: 37.
  - Unit traps: `CAD/6627T67_Stepper Motor.STEP` = inches; `CAD/RAMPs14.stp` = meters.
- **Stale docs noted:** `BOM.csv` still references missing root `HyperCube_Z_Carriage_Printed_Bushing.stl` and `stl/L45/HyperCube_Z_Carriage_12mm_L45_bore_12.45mm.stl` (disk had `12.48mm` at `08:14`, now also `12.50mm`). `OpenQuestions.md` still has 6 physical measurements to confirm.
- **`uploaded_stls.json` (5 watertight STLs archived in `Documentation/cad/sources/`):** `3-way-2020.stl` (1,000 tris, 55×55×55), `2020_Extruder_Motor_Mount.stl` (6,908 tris, 86×41×45), `RAMPS_mount.stl` (4,980 tris, 62.3×116×20.5), `RepRapDiscount_Smart_Controller_mount.stl` (2,302 tris, 25.66×79.57×10), `EndStopNano_8mm.stl` (2,160 tris, 18×17.5×14).
- **`PlayReferenceAnalysis.md` patterns adopted from `play-complete.sc`:** subassembly tree matching build order, external linked `vitamins/` library, `configs` variant suppression (`As_Built` vs `Redesigned_Z_Bushing`), kinematic couplings (`screw` lead=8.0, `rack_pinion` CoreXY radius=6.3662), functional fastener names, `cable_routes`, honest `"assumed"` names, parametric master frame.
- **`Inspiration/jxy1_scs_compliant_bushing.scad` (MIT, 338 lines):** Parametric SCS8UU/10UU/12UU/8LUU/10LUU/12LUU compliant-bushing generator (`bore_d = rod_d + 2 * radial_clearance`, `wall_t = 2 * wall_loops_per_side * extrusion_width`, default `0.45 mm` Classic walls, Aligned/Back seam, 10 teeth for 8 mm / 12 teeth for 10–12 mm, 55° bore chamfers, `hex_nut`/`heatset`/`self_tap` retention).

### `Documentation/scripts/` (9 Python scripts, all hardcode `ROOT`)
1. `build_as_built_cad.py` (`31,509 B`) — `build123d` multi-part B-Rep STEP + GLB generator.
2. `build_assembly_and_verify.py` (`72,321 B`) — builds `assembly.yaml`, `BOM.csv`, verification checks, assembly renders.
3. `compute_kinematics.py` (`5,311 B`) — mating-face stack-ups, belt planes, rod/leadscrew offsets, screw lengths.
4. `generate_docs.py` (`31,674 B`) — regenerates Markdown docs & high-tri STL renders from JSON/YAML.
5. `inspect_cad_sources.py` (`5,416 B`) — extracts metadata/units/bboxes from `CAD/` and root files.
6. `measure_bores_and_traps.py` (`8,062 B`) — cross-section measurement of rod bores/seats/groove mounts.
7. `measure_slices_exact.py` (`8,778 B`) — 2D cross-sections + contact sheets (**hardcodes `C:\Users\Basil Saeed Bari\.gemini\...` at line 200**).
8. `measure_stls.py` (`15,656 B`) — measures all STLs → `stl_measurements.json` + ortho/iso PNGs.
9. `render_photo_matched.py` (`6,477 B`) — renders CAD views matched to `Images/MyOwn/` → `compare_sheet_{1,2}.png`, `cad_overview_as_built.png`.

---

## 8. Timeline of Events Observed (`2026-12-30`)

- `00:15` — `XY_Joiner_8mm_v1.1.{stl,sc}` created.
- `01:58`–`02:26` — `Z_Carriage_12mm_L45_bore_12.48mm.stl` + `HyperCube_AsBuilt.sc` (`13.67 MB`) + `03_xy_gantry_*` screenshots saved.
- `08:11:34` — Other agent modified `CAD_Assembly/printed_parts/Dual_bushing_holder.sc` (`331,495 B`).
- `08:14`–`08:17` — Ledger performed full read-only exploration, remote check (empty), license/PII/EXIF/photo audit; paused for user approval. SolidCraft lock (`PID 17648`) actively refreshing.
- `08:21:35` — Other agent saved `HyperCube_AsBuilt.sc` (`13.67 MB` → `20.85 MB`, adding X-carriage/hotend).
- `08:22`–`08:23` — Ledger ran `git init -b main`, set `core.autocrlf false`, wrote `.git/info/exclude`, staged (`0` changes during `git add`), committed `44c6e65`, pushed to `origin/main`. Between staging & end of push (`08:23:09`–`08:23:42`), other agent created 7 `04_*.png` screenshots.
- `08:33`–`08:54` — Other agent added `04_travel_*` PNGs and updated `04_x_carriage_side.png` (`203,866 B`).
- `08:59` — Ledger committed & pushed 11 `04_*.png` screenshots (`8247203`), noting `HyperCube_AsBuilt.sc` hadn't been re-saved since `08:21:35`.
- `09:00`–`09:15` — Other agent updated `HyperCube_Z_Bushing_Fit_Test_Ring.sc`, `mk8_extruder_APPROX.sc`, `RepRapDiscount_LCD_mount.sc`, `HyperCube_AsBuilt.sc` (`38.20 MB`), added `12.52/12.55mm` fit-test STLs/3MF, `04_nozzle_reach_vs_bed_top.png`, `05_*` screenshots, and closed SolidCraft (lock gone).
- `09:30`–`09:33` — Ledger verified `Fit_Test_Ring_52_55mm.3mf` clean, committed & pushed `9045817` (`0` changes during staging; push took `2m45s`).
- `20:29`–`23:00` — Evening session (uncommitted): `enstopmicroswitch12mm.scad`, `microswitch_submini_APPROX.sc`, `Z_Endstop_Holder_APPROX.sc`, 5 SHCS screw vitamins (`m3x10/16/30`, `m5x8/10`), `Z_Carriage_12mm_L45_bore_12.50mm.stl` + `50mm.3mf`, updated `HyperCube_Z_Carriage_Printed_Bushing.{sc,step}` & `HyperCube_AsBuilt.sc` (`38.32 MB`), **two >130 MB `.step` exports**, `06_*`/`07_*` screenshots, `README_APPROX_AND_OPEN.md`. Earlier `.bak` files mostly cleaned up.
- `23:06`–`23:11` — Context dumps written: `Vektor_Context.md` (`28,741 B`), `Caliper_Context.md`, and now `Ledger_Context.md`.

---

## 9. Restructure Checklist & Gotchas for Next Ledger Session

1. **Before running `git add -A` after restructuring:**
   - Decide what to do with the two **>100 MB** files: `CAD_Assembly/HyperCube_AsBuilt.step` (`136.29 MB`) and `CAD_Assembly/HyperCube_Redesigned_Z_Bushing.step` (`131.19 MB`) — **exclude or Git LFS / GitHub Releases**.
   - Update path-anchored entries in `.git/info/exclude` (`/Reference/`, `/Images/Builds/`, `/CAD/<McMaster>.STEP`) to match new paths — or create a tracked `.gitignore` (remember `.git/info/exclude` is local-only and invisible on GitHub!).
   - Keep `*.bak`, `*.lock`, `*.~*`, `*.tmp`, `*.swp`, `*.part`, `*sync-conflict*`, `__pycache__/`, `*.pyc`, `.DS_Store`, `Thumbs.db`, `desktop.ini`.
   - Use `git mv` where possible (or verify `git status` shows clean renames `R100`) — note `core.ignorecase = true` on Windows, so pure case-only renames require two-step `git mv foo tmp && git mv tmp Foo`.
2. **Before committing new evening files:**
   - Secret-check `3mf/Z_Carriage_12mm_L45_bore_50mm.3mf`.
   - Check license/origin of `Documentation/cad/sources/enstopmicroswitch12mm.scad` (and verify typo `enstop`).
   - Decide whether `Vektor_Context.md`, `Caliper_Context.md`, and `Ledger_Context.md` should be committed or kept local/ignored.
3. **Optional hygiene / follow-ups for the user:**
   - Add root `README.md` summarizing project goals, exclusions (`Reference/`, `Images/Builds/`, McMaster STEPs), and license attributions (MIT `Inspiration/`, GPLv3 `Configuration.h` + `firmware.bin` obligation, Tech2C attribution).
   - Consider Git LFS for `HyperCube_AsBuilt.sc` (`38.32 MB`) and large binary `.step`/`.stp`/`.sc` files if history keeps ballooning (`.git/` is already `146.35 MB` after 3 commits).
   - Fix hardcoded `ROOT` in `Documentation/scripts/*.py` (especially `measure_slices_exact.py:200` which contains `C:\Users\Basil Saeed Bari\...`). Note `Documentation/` scripts and Markdown cross-links will also break if `Original/`, `CAD/`, `Documentation/`, etc. are moved without updating paths!
   - Re-check `BOM.csv` stale Z-carriage STL paths and `Original/Configuration.h` (SKR v1.3 vs RAMPS 1.4).
   - Still no DIY BLTouch-style probe design exists (unless added after `23:11`).
4. **Push behavior:** Last ~40 MB delta push (`9045817`) took `2m45s` silently (non-TTY). Wait patiently; pass `GIT_TERMINAL_PROMPT=0` so commands fail instead of hanging on auth.

---

## 10. Explicit Gaps — What Ledger Has NOT Read / Verified

To stay 100% honest after compaction, Ledger did **not** read or inspect:
- `Vektor_Context.md`, `Caliper_Context.md` (other agents' dumps — read them independently if needed).
- `CAD_Assembly/README_APPROX_AND_OPEN.md` (`15,987 B`, created `23:00:46`).
- `Documentation/cad/sources/enstopmicroswitch12mm.scad` (`9,169 B`, created `20:29:05`).
- `Documentation/assembly.yaml`, `Documentation/data/{cad,exact_features,play_reference_analysis,stl,targeted_bores,verification}.json`, and individual `Documentation/Parts/*.md` (28 files).
- Full bodies of the 9 Python scripts (only docstrings/first 15 lines, `measure_slices_exact.py:185-214`, and regex scans).
- Visual contents of `CAD_Assembly/screenshots/01_*`, `02_z_bed*`, `02_z_carriage_{left,right}*`, `03_*` (except `03_xy_gantry_iso.png`), `04_*`, `05_*`, `06_*`, `07_*`.
- Visual contents of `Images/Original/` (except `vlcsnap-...jpg`).
- Contents of `CAD_Assembly/HyperCube_AsBuilt.sc` (skipped opening directly while SolidCraft held lock) and the 5 new SHCS `.sc` / `Z_Endstop_Holder_APPROX.sc` / `microswitch_submini_APPROX.sc` files.
- `3mf/Z_Carriage_12mm_L45_bore_50mm.3mf` metadata.
- Whether `https://github.com/BasilSaeedBari/HyperCube-Reforged` is set to **public** or **private** on GitHub.
- Commit message scratch files created earlier in Ledger's brain scratch dir: `C:\Users\Basil Saeed Bari\.gemini\antigravity\brain\bbf63de6-a1b9-4b98-a3a9-37b7ae75aed8\scratch\commit_msg*.txt` (not in repo).
