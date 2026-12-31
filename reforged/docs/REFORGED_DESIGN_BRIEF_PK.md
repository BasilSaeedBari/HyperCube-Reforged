# HyperCube Reforged — Local Design Brief (Pakistan Edition)

> **Status:** Active constraint & ideation document (no CAD designed yet).
> **Origin:** User direction (`2026-12-31T22:45+05:00`) establishing real-world **Pakistan supply-chain, PKR cost, and 3D-printer-only** constraints for **HyperCube Reforged**.
> **Companion doc:** [`MECHANICS_AND_UPGRADE_IDEAS.md`](MECHANICS_AND_UPGRADE_IDEAS.md) *(note: expensive/imported ideas there such as MGN rails, Gates 9 mm belts, and imported toothed idlers are **deprioritized / out of scope** for Reforged PK v1).*

---

## 1. Core Philosophy & Hard Constraints (Pakistan Market)

HyperCube was originally designed by Tech2C as a versatile **CNC / plotter / 3D printer** platform, which drove multi-plate modular toolheads. **HyperCube Reforged** is specifically a **low-cost, high-rigidity, locally buildable 3D printer for Pakistan**:

| Constraint / Reality | Local Cost / Supply Context | Design Rule for Reforged PK v1 |
|---|---|---|
| **No MGN linear rails** | Expensive & imported | **Smooth linear rods ONLY** (`Ø8`, `Ø10`, `Ø12 mm` hardened steel rods stocked locally) |
| **No imported toothed GT2 idlers** | Expensive & imported | Use standard locally available **`623ZZ` / `625ZZ` (or `F623ZZ` / `F625ZZ`) ball bearings** + **washers/printed inner-race shims as flanges** *(note: CAD models may use `F`-series stand-ins for clean geometry)* |
| **Replace expensive linear bearings** | `LM8LUU` costs **~Rs 500 + Rs 250** (shipping/parts ≈ **~Rs 750/pc**) | Use **printed PETG/PLA compliant linear bushings** (`~15–20 g` ≈ **Rs 50–80**, `~10×` cheaper!) integrated into rigid monolithic parts or cheap swap-in sleeves |
| **Stock `300 mm` T8 leadscrew** | Local stores sell **300 mm stock cut length** | Design Z-axis envelope & frame math around **`leadscrew_l = 300 mm` stock** (no custom cut lengths) |
| **No inductive sensor** | Inductive probes only sense metal (fail on glass/mirror beds) | Integrate **[BFPTouch](https://www.printables.com/model/454827-bfptouch-poors-man-bltouch-a-simple-cheap-neat-pre)** ("Poor Man's BLTouch": cheap `SG90`/micro-servo + subminiature microswitch + pin) |
| **X limit switch = microswitch on toolhead** | Minor note: Tech2C intended a microswitch rather than RepRap endstop PCB; no need to alter original baseline | Mount a **subminiature microswitch directly on the toolhead**, striking a flat face on the left `XY_Joiner` (eliminates rod-mounted `EndStopNano_8mm`!) |
| **Simplify multi-part CNC toolhead** | Too many bolted plates add slop, cost, fasteners, and weight | **Consolidate** toolhead and `XY_Joiner` into **fewer, stiffer monolithic printed parts** (while preserving one simple swap seam for future hotends like Prusa!) |

---

## 2. Engineering Evaluation of Each Proposed Idea

### A. `623ZZ` / `625ZZ` + Washers Instead of Imported Toothed Idlers
- **Verdict: 100% sound — validated by math!**
  - Paired `623ZZ`/`F623ZZ` `L10` fatigue life at `40 N` belt tension is **`~82,000–231,000 km`** — radial load is never the bottleneck.
  - **Prefer `625ZZ` (`5×16×5 mm`) where space allows** (often cheaper/easier locally, M5 axle is far stiffer than M3, and `Ø16 mm` OD cuts GT2 tooth-side bend fatigue and chordal ripple significantly vs. `Ø10 mm` `623ZZ`!).
- **Critical stack-up trap to prevent in Reforged CAD:**
  - Never let a wide flange washer press against the **outer race** (locks the bearing!).
  - Stack order: `bearing ear` → **small inner-race shim** (printed ring or `Ø5–6 mm` OD washer touching *only* the inner race!) → `623ZZ / 625ZZ` → inner-race spacer → `623ZZ / 625ZZ` → small inner-race shim → `big flange washer` (or printed belt-flange lip with radial clearance!) → bolt head / nut.
  - Better yet: **smooth shank / shoulder bolt or M3/M5 partial-thread bolt** so threads don't chew inside the bearing inner race.

### B. Monolithic Toolhead with Integrated Printed Bearings
- **Pros:**
  - Eliminates **`4× LM8UU`**, `X_Carriage_beltclamp` complexity, separate `Dual_bushing_holder`, `E3D_mount`↔`X_Carriage` 4-bolt joint, and `EndStopNano_8mm` rod clamp!
  - Dramatically **higher rigidity** (zero stacked bolted tolerance), **lower moving mass** (faster input shaper & acceleration), and **much lower PKR cost**.
- **Risks & Smart Mitigations (Design Rules for When We Build It):**
  1. **Print orientation conflict:** Compliant bushing teeth **must print bore-vertical (`Z`)** for concentric lands & zero stair-stepping. Designing the toolhead around **X-rod-axis vertical** keeps the teeth pristine while using teardrops/chamfers on perpendicular screw holes.
  2. **Wear vs. reprint cost:** Either print the whole lightweight core fast/cheap, **OR** use **one-piece monolithic housings that accept Rs 10–15 snap-in compliant printed sleeves** (from the MIT `references/compliant_bushing_mit/` pattern — lets you swap worn bushings in 10 minutes without re-mounting the hotend/BFPTouch/wiring!).
  3. **Heat resistance:** Keep printed X-bushing teeth thermally isolated from the E3D heater block (`≥ 15 mm` air gap + heatsink fan flow); prefer **PETG** (higher `T_g ≈ 80 °C` than PLA `55–60 °C`) anywhere near the hotend.
  4. **Future hotend swaps (roadmap: Prusa hotend):** Keep the **bearing carrier** monolithic, and put **one clean 2–4 bolt front seam** only if/when swapping toolhead fronts (instead of Tech2C's 6 stacked CNC plates).

### C. Monolithic `XY_Joiner` with Integrated Printed Y Bearings
- **Pros:**
  - Huge cost saver: replaces **`2× LM8LUU` (~Rs 1,500 saved!)**, **`2× XY_Clamp_v1.1`**, and **`8× M3` bolts/nuts**!
  - Guarantees **perfect built-in concentricity** between the Y bearing bore and the X-rod sockets.
  - **Print orientation is ideal:** Y-bearing bore vertical along `Z` → clean continuous-perimeter compliant teeth, zero supports!
- **Critical Math Fixes to Bake In:**
  1. **Bearing land length (Abbe yaw stiffness):** A single `45 mm` printed Y bushing (`c ≈ 0.05 mm`) allows **`422 µm` yaw play** across the `358 mm` X span. Split into **two `18–20 mm` compliant bearing lands separated by a `20–30 mm` air gap (`60–70 mm` total span)** — cuts friction, doubles yaw stiffness, and improves dust/lube tolerance!
  2. **Parallel-rod overconstraint:** Remember dual rigid Y rods have **3 redundant constraints**. Give the **follower-side `XY_Joiner`** slightly looser radial clearance (or subtle compliant X-flexure teeth) so slight frame twist never binds the gantry!
  3. **Fix the `1.00 mm` belt-plane twist & `F623ZZ` flange graze** at the same time (`belt_plane_gap = 14.00 mm` matching `XY_Idler`!).

### D. Stock `300 mm` T8 Leadscrew (Z Axis)
- **Constraint:** All Z-axis height math must assume **`leadscrew_l = 300 mm`** off-the-shelf cut stock.
- **Usable Z travel check (rough `EST`):** Subtract flexible coupler/motor shaft engagement (`~25–30 mm`), nut mount & bed-stack margin (`~30–40 mm`), and top clearance (`~5–10 mm`) → roughly **`~220–235 mm` max leadscrew travel** (frame height + nozzle/bed height determine actual printable `build_z` — to be derived exactly in Part 2 math doc!).
- **Reminder:** Verify which T8 pitch local Pakistani vendors stock cheaply (`T8×8` back-drives on power-off; `T8×2` is self-locking — keep `T8×8` default unless `T8×2` costs the same!).
- **Z-Carriage binding reminder:** Keep printed Z-bushing precision contact span **`≥ 60 mm`** (or **dual spaced lands spanning `100–120 mm`**!) to stay well away from the `μ_crit = 0.076` front-edge IGUS binding cliff found in [`MECHANICS_AND_UPGRADE_IDEAS.md`](MECHANICS_AND_UPGRADE_IDEAS.md).

### E. Integrated `BFPTouch` Probe on Toolhead
- **Reference:** [Printables #454827 — BFPTouch ("Poor Man's BLTouch")](https://www.printables.com/model/454827-bfptouch-poors-man-bltouch-a-simple-cheap-neat-pre)
- **Why it beats inductive sensors for Pakistan:** Works on **glass, mirror, masking tape, PEI, and bare aluminum**; uses cheap locally stocked parts (micro servo + subminiature microswitch/optical + steel pin/nail) instead of an expensive imported BLTouch.
- **Integration watch-outs (before CAD):**
  1. **Compact `NOZZLE_TO_PROBE_OFFSET`:** Keep probe close to the nozzle to maximize probeable bed area and minimize bed-tilt Abbe error.
  2. **Thermal protection:** Place the `SG90`/micro-servo behind or beside the **cold heatsink zone** (not next to the heater block or blowing hot bed air) so plastic gears/housing don't soften.
  3. **Rigid mounting & retracted clearance:** Mount directly into the monolithic toolhead body (no floppy extension arm); verify retracted pin tip clears **`≥ 3–4 mm` above the nozzle tip** and deployed tip extends **`≥ 2–3 mm` below the nozzle**.
  4. **Electrical:** Check RAMPS 1.4 5V servo rail current capacity (`SG90` spikes can brown out Arduino Mega's onboard 5V regulator — note whether an external 5V buck or jumper is needed!).
  5. **Dimension tag:** Exact BFPTouch mounting hole spacing and body envelope are **`UNKNOWN`** until Printables `#454827` STLs/specs are downloaded and measured.

### F. X-Axis Limit Switch (Microswitch on Toolhead)
- **Huge simplification:** Moving a standard subminiature microswitch directly onto the monolithic toolhead:
  - Eliminates `EndStopNano_8mm` clipped onto the `8 mm` X rod (no slipping, rotating, or stolen X travel!).
  - Rides inside the **existing hotend cable loom** (zero extra rod-side wiring!).
  - Strikes a **dedicated flat rigid stop face** on the left `XY_Joiner` (never the moving belt or bearing flange!).
- **Watch-out:** Place the microswitch so the lever actuates **squarely and cleanly** *before* the toolhead hard-bottoms against `XY_Joiner`, preserving maximum X travel across the bed.

---

## 3. Updated Priority Shift for Pakistan Reforged v1

**Promoted to Core PK-v1 (Cost-Down + Stiffness + Printability):**
- Smooth rods only (`Ø8` X/Y — or `Ø10` if locally cheap; `Ø12` Z)
- Local `623ZZ` / `625ZZ` bearings + washers with **inner-race shims** & smooth axles
- **Monolithic `XY_Joiner`** with **split dual-land (`60–70 mm`) printed compliant Y bushings** + `14.00 mm` unified belt plane
- **Monolithic toolhead** with integrated/replaceable printed X bushings + inline **belt clamp/tensioner** + **`BFPTouch`** + **on-toolhead microswitch** (X-endstop)
- Stock **`300 mm` T8 leadscrew** + **longer / dual-land printed Z bushings** (eliminating `LM12LUU` & fixing IGUS binding!)

**Deprioritized / Deferred (Too Expensive or Imported for PK v1):**
- MGN12H / MGN9H linear rails
- Imported Gates `9 mm` belts & imported toothed GT2 idlers
- 3-point kinematic triple-Z bed / 4-motor AWD CoreXY (keep in backlog as optional future variants)

---

## 4. Open Questions & Checks Before Designing `reforged/` CAD
1. **Local rod & bearing availability (PKR check):** Are `Ø10 mm` smooth rods and `625ZZ` (`5×16×5`) bearings easy and cheap to source locally vs. `Ø8 mm` and `623ZZ`?
2. **Replaceable sleeves vs. pure monolithic:** On the toolhead and `XY_Joiner`, do you prefer **pure 1-piece** (simplest, zero play) or **monolithic body + Rs 10–15 snap-in compliant sleeves** (easy wear replacement)?
3. **BFPTouch reference files:** Download Printables `#454827` STLs (check its license!) into `references/` so exact servo, flag, and nozzle-offset dimensions can be measured before designing the toolhead.
4. **Belt tensioner choice:** On-`XY_Idler` sliding shuttle (keeps toolhead light!) vs. on-toolhead threaded tension block (easier access from front!).
5. **Filament near hotend:** Confirm PETG/ABS availability locally for the monolithic toolhead & Z bushings (heat tolerance vs. PLA).

---

## 5. Confirmed Update (`2026-12-31T22:51+05:00`) — `Ø10 mm` Rods, `635ZZ`, Snap-In Sleeves & `BFPTouch` Specs

### A. Confirmed Local Availability (Pakistan)
- **`Ø10 mm` smooth hardened steel rods:** cheap and widely stocked locally (**`2.44×` stiffer** than `Ø8 mm`!).
  - `30 N` belt side-pull deflection on `L = 303 mm` Y rod drops from **`432.4 µm` → `177.1 µm`** (pinned) or **`108.1 µm` → `44.3 µm`** (fixed-fixed).
- **`635ZZ` (`5×19×6 mm`) ball bearings:** cheap and widely stocked locally (`C_dyn ≈ 2,340 N`).
  - **Single `635ZZ` vs. paired `F623ZZ` (`3×10×4 mm` ×2):**
    - `6 mm` bearing width matches a `6 mm` GT2 belt on **1 bearing** (no double-stacking needed!).
    - `Ø19 mm` OD (`R = 9.5 mm`) is **`1.9×` larger** than `623ZZ` (`Ø10 mm`) → gentler GT2 tooth bending, quieter, less chordal ripple.
    - `Ø5 mm` bore takes a stiff M5 axle (eliminates M3 bending).
    - **ISO 281 `L10` fatigue life at `40 N` belt tension:** **`4,224,994 km`** (`90°` wrap) / **`1,493,761 km`** (`180°` wrap) — **`~18×`** paired `F623ZZ`!
  - **Stack-up watch-out:** `635ZZ` is `6 mm` wide matching a `6 mm` belt, so give `~0.5–1.0 mm` axial belt margin via **inner-race shims** between the wide flange washers (never let flange washers touch the outer race!). Account for `+9 mm` wider pulley footprint vs. `623ZZ` in Reforged `XY_Idler` and `XY_Joiner`.

### B. Universal `LM10UU / LM10LUU` Pocket + Snap-In Replaceable Compliant Sleeves
**Core DFM + compatibility decision:**
- Bore monolithic housings (toolhead & `XY_Joiner`) to **standard metal bearing OD** (`LM10UU`: `Ø19 × 29 mm`; `LM10LUU`: `Ø19 × 55 mm`; Z stays `LM12LUU`: `Ø21 × 57 mm` or dual `LM12UU`).
- Ship **printed PETG/PLA compliant `insert_sleeve`s** as the default ultra-budget option, **100% drop-in interchangeable** with metal `LM10UU`/`LM10LUU` (or `LM12UU`/`LM12LUU`) if any builder prefers steel ball bearings!
- **Why `Ø10 mm` (`LM10`) makes printed sleeves dramatically better:**
  - Radial wall `(OD − ID)/2`: `LM8` = `3.50 mm` (tight), **`LM10` = `4.50 mm`!** With a `1.5 mm` compliant tooth flute, `LM10` keeps **`3.00 mm` (~`6.7` perimeters @ `0.45 mm`)** of solid outer shell — rounder, stiffer, longer-wearing.
- **Why snap-in sleeves solve the printability / overhang rule:**
  - **Sleeves print standalone, bore-vertical (`Z`)** → **0 overhangs, 0 bridges**, razor-crisp continuous folded teeth, swap worn sleeve in 5 minutes without dismantling hotend/wiring!
  - **Housings (monolithic toolhead & `XY_Joiner`)** can now orient flat on the build plate for **minimum/zero overhangs and bridges** (using `45°` teardrop horizontal bearing pockets or flat-bottomed split clamps).

### C. Measured `B02 — BFPTouch` Specs (Printables `454827`, Bruno Porto)
- **Licence:** **CC BY 4.0** (commercial use allowed with attribution to Bruno Porto).
- **Verified geometry:**
  - Main M3-nut housing outer envelope: **`24.5 × 46.5 × 25.0 mm`** (`STL`).
  - Optical flag: **`16.87 × 16.0 × 9.2 mm`** (`BREP + STL` verified, `≤ 0.015%` vol diff).
  - **BLTouch-footprint mounting!** Designing one standard **BLTouch-footprint pad** on the Reforged toolhead gives instant compatibility with `BFPTouch`, `BLTouch`, `CRTouch`, and `3DTouch`.
- **Hardware & BOM notes:**
  - **Servo:** TowerPro **`SG90` 9g** micro servo (**requires external `5V` rail on RAMPS 1.4** to avoid Mega regulator brownouts!).
  - **Sensor:** **`TCST2103` RepRap optical endstop** (**matte black flag required**!).
  - **Fasteners:** `2× M3×10` (optical endstop), `1× M3×30` (probe pin), **`2× 2×8 mm` self-tapping** (servo — flag non-M3/M5!), cut pen spring.
  - **Firmware:** Marlin / Duet RRF / Klipper examples documented in Printables `454827` PDF.
  - **Thermal placement rule:** Keep **away from hotend heatsink fan exhaust** (thermal drift on servo & optical sensor).
  - **Source reference note:** Full local dataset cited as `Inspiration/BFPTouch/454827-*.pdf` (not yet copied into this repo's `references/` folder — add with CC BY 4.0 attribution when starting Reforged toolhead CAD).

---

## 6. Frame Joining Ideation (`2026-12-31T23:07+05:00`) — Blind ("Shadow") Joints vs. `3-Way-2020` Brackets

- **What it is:** Drill a `Ø5.2–5.5 mm` access hole through the side of one 2020 rail, **tap the center bore (`~Ø4.2 mm`) of the mating rail to `M5`**, and bolt straight through with an `M5×16` / `M5×20` SHCS (Voron / RatRig style).
- **Verdict for Pakistan / Reforged:** **Worth getting a decent HSS `M5` tap + tap wrench + `5.5 mm` drill bit** (reusable across every future printer build!), *provided you already have or can borrow a basic hand drill* and print a **centered 2020 drill-guide jig**.
- **Pros:**
  - **Zero `5 mm` outer wrap** → flush exterior for cheap enclosure panels (acrylic / MDF / corrugated plastic).
  - **Frees internal corner real estate** (no `3-way-2020` fighting `XY_Motor`, `XY_Idler`, or `PSU` clearance).
  - **Zero plastic creep** at high-preload frame joints (`M5` clamps bare aluminum face-to-face).
- **Watch-outs / Cons:**
  - **Verify local 2020 center-bore ID first** (standard `Ø4.2 mm` taps cleanly to `M5`; cheap non-standard extrusions can vary!).
  - **Racking strength:** A single `M5` bolt in the center has a small friction radius — still pair blind joints with **flat corner shear plates / cheap gussets** OR **bolted side panels** to prevent parallelogram racking.
  - **Unforgiving of crooked cuts:** Check extrusion cut ends with a square before tapping (even `0.5°` slant pulls the whole frame crooked).
  - **Broken tap / stripped thread risk:** Use **HSS** (not brittle cheap carbon steel), lubricate with WD-40 / cutting oil, back out every half-turn, and avoid over-torquing soft 6063 aluminum.
- **Best Reforged architecture:** Support **both** in the parametric frame (`corner_type = "blind_joint" | "3way_printed"`) so builders without a drill/tap aren't locked out!
