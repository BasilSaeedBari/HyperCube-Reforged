/*
 * JXY1-300 — Parametric Printable SCS-Series Compliant Linear Bushing Generator
 * License: MIT (Clean-room implementation for JXY1-300 CoreXY 3D Printer)
 *
 * Implements the JXY1-300 Printed-Bearing Drop-In Interface Contract:
 *   - Identical W x L x H outer envelope, h axis height, and B x C 4-hole pattern
 *     as standard aluminium SCS8UU, SCS10UU, SCS12UU, SCS8LUU, SCS10LUU, SCS12LUU.
 *   - Drop-in consumable replacement with ZERO sheet-metal CAD changes.
 *   - Inner bearing surface uses continuous-perimeter radial compliant teeth tuned
 *     to an exact even multiple of slicer extrusion width (zero gap-fill, zero
 *     retraction blobs on the sliding lands, gentle radial self-centering).
 *
 * CRITICAL PRINT ORIENTATION:
 *   All parts are generated ALREADY ORIENTED FOR PRINTING:
 *   - Bore axis vertical along +Z (part stands on its axial end face at Z = 0).
 *   - Set Slicer Wall Generator = Classic (recommended for crisp folded teeth),
 *     Line Width = extrusion_width (e.g. 0.45 mm), Wall Loops >= tooth_wall_pairs,
 *     Seam Position = Aligned/Back (outside teeth), Infill = 0% (for insert_sleeve)
 *     or 25-40% Gyroid (for scs_monolithic housing body).
 *   See docs/PRINTING_SCS_BUSHINGS.md for full slicing, filament, and break-in guide.
 */

/* [1. Preset & Output Mode] */
// Select SCS bearing size preset (dimensions verified against RFU/NZMB/Dold/CAXTool datasheets)
scs_preset = "SCS8UU"; // ["SCS8UU", "SCS10UU", "SCS12UU", "SCS8LUU", "SCS10LUU", "SCS12LUU", "CUSTOM"]

// Part type to generate:
// - scs_monolithic: 1-piece drop-in SCS block with integrated compliant teeth
// - insert_sleeve: standalone LM-UU/LUU compliant bushing sleeve (fits aluminium SCS or printed shell)
// - scs_housing_shell: outer SCS block accepting a press-fit insert_sleeve or metal LM-UU
// - fit_test_ring: quick 10 mm tall bore-clearance test ring (print first to dial in radial_clearance!)
part_mode = "scs_monolithic"; // ["scs_monolithic", "insert_sleeve", "scs_housing_shell", "fit_test_ring"]

// Fastener retention method inside the SCS block (ignored for insert_sleeve / fit_test_ring)
fastener_style = "hex_nut"; // ["hex_nut", "heatset", "self_tap"]

/* [2. Fit & Slicer Tuning (IMPORTANT)] */
// Radial clearance over nominal rod diameter (mm). Start at 0.12 mm; typical range 0.10-0.20 mm.
// Bore diameter = rod_d + 2 * radial_clearance. Tune with fit_test_ring until hand-slideable!
radial_clearance = 0.12; // [0.05:0.01:0.30]

// Exact slicer extrusion / line width in mm (0.45 for PrusaSlicer/Orca 0.4 nozzle; 0.48 for S3D/Cura)
extrusion_width = 0.45; // [0.30:0.01:0.70]

// Number of perimeter loops PER SIDE of each tooth/wall (total lines across tooth = 2 * wall_loops_per_side)
// Example: 2 => 4 lines across each tooth (2 in + 2 out) -> set Slicer Wall Loops >= 2 (4 recommended for monolithic)
wall_loops_per_side = 2; // [1:1:4]

// Number of inward compliant sliding teeth (0 = auto: 10 for 8mm, 12 for 10/12mm)
num_teeth_override = 0; // [0:1:20]

// Entry chamfer at both ends of bore (eliminates elephant's foot & eases rod insertion)
bore_chamfer = 0.6; // [0.0:0.1:1.5]

// Chamfer angle in degrees from horizontal (55 deg prints cleanly without support)
chamfer_angle = 55; // [45:5:70]

// Press-fit radial clearance between insert_sleeve OD and scs_housing_shell bore (mm)
shell_press_clearance = 0.08; // [0.00:0.02:0.25]

// Include LM-series external circlip grooves on insert_sleeve (for snapping into aluminium SCS blocks)
include_circlip_grooves = true;

/* [3. Custom Dimensions (used only when scs_preset == "CUSTOM")] */
custom_rod_d  = 8.0;
custom_W      = 34.0;
custom_L      = 30.0;
custom_H      = 22.0;
custom_h      = 11.0;
custom_B      = 24.0;
custom_C      = 18.0;
custom_screw  = 4.0;  // 4 = M4, 5 = M5
custom_lm_od  = 15.0;
custom_lm_len = 24.0;

/* [Hidden] */
$fn = 96;

// Preset table: [rod_d, W, L, H, h, B, C, screw_m, lm_od, lm_len, groove_d, groove_w, groove_span, auto_teeth]
function get_spec(p) =
    p == "SCS8UU"   ? [ 8.0, 34.0, 30.0, 22.0, 11.0, 24.0, 18.0, 4, 15.0, 24.0, 14.3, 1.1, 17.5, 10] :
    p == "SCS10UU"  ? [10.0, 40.0, 35.0, 26.0, 13.0, 28.0, 21.0, 5, 19.0, 29.0, 18.0, 1.3, 22.0, 12] :
    p == "SCS12UU"  ? [12.0, 42.0, 36.0, 28.0, 15.0, 30.5, 26.0, 5, 21.0, 30.0, 20.0, 1.3, 23.0, 12] :
    p == "SCS8LUU"  ? [ 8.0, 34.0, 58.0, 22.0, 11.0, 24.0, 42.0, 4, 15.0, 45.0, 14.3, 1.1, 35.0, 10] :
    p == "SCS10LUU" ? [10.0, 40.0, 68.0, 26.0, 13.0, 28.0, 45.0, 5, 19.0, 55.0, 18.0, 1.3, 44.0, 12] :
    p == "SCS12LUU" ? [12.0, 42.0, 70.0, 28.0, 15.0, 30.5, 50.0, 5, 21.0, 57.0, 20.0, 1.3, 46.0, 12] :
    [custom_rod_d, custom_W, custom_L, custom_H, custom_h, custom_B, custom_C,
     custom_screw, custom_lm_od, custom_lm_len, custom_lm_od - 0.8, 1.2, custom_lm_len * 0.72, 10];

spec        = get_spec(scs_preset);
rod_d       = spec[0];
W           = spec[1];
L           = spec[2];
H           = spec[3];
h_axis      = spec[4];
B_pitch     = spec[5];
C_pitch     = spec[6];
screw_m     = spec[7];
lm_od       = spec[8];
lm_len      = spec[9];
groove_d    = spec[10];
groove_w    = spec[11];
groove_span = spec[12];
n_teeth     = (num_teeth_override > 0) ? num_teeth_override : spec[13];

// Derived compliant-tooth dimensions
bore_d      = rod_d + 2 * radial_clearance;
wall_t      = 2 * wall_loops_per_side * extrusion_width; // exact even multiple of extrusion_width
chamfer_h   = bore_chamfer * tan(chamfer_angle);

// Mounting hole geometry (for M4 or M5)
// Note: In print orientation, bore is along Z, mounting base is at Y = -h_axis (normal -Y),
//       crown top is at Y = +(H - h_axis), width W is along X in [-W/2, +W/2], length L is along Z in [0, L].
screw_clear_d   = (screw_m == 4) ? 4.4 : 5.4;
self_tap_d      = (screw_m == 4) ? 3.5 : 4.4;
heatset_d       = (screw_m == 4) ? 5.6 : 6.8;  // standard M4 (OD~6.0) / M5 (OD~7.1) brass inserts
heatset_depth   = (screw_m == 4) ? 8.5 : 10.5;
nut_af          = (screw_m == 4) ? 7.25 : 8.25; // M4 (7.0 AF) / M5 (8.0 AF) + 0.25 print clearance
nut_h           = (screw_m == 4) ? 3.5  : 4.5;  // M4 (3.2 H) / M5 (4.0 H) + 0.3..0.5 clearance
nut_setback     = 3.5; // solid plastic thickness between mounting face (Y=-h_axis) and nut trap face

// Sanity checks echoed to console
echo(str("JXY1-300 SCS Bushing | preset=", scs_preset, " mode=", part_mode,
         " | W=", W, " L=", L, " H=", H, " h=", h_axis,
         " | B=", B_pitch, " C=", C_pitch, " M", screw_m,
         " | bore_d=", bore_d, "mm (rad_clr=", radial_clearance, "mm)",
         " | tooth_w=", wall_t, "mm (", 2*wall_loops_per_side, " lines @ ", extrusion_width, "mm)"));

// ==================== TOP-LEVEL DISPATCH ====================

if (part_mode == "insert_sleeve") {
    compliant_sleeve(od = lm_od, id = bore_d, length = lm_len,
                     teeth = n_teeth, tw = wall_t,
                     with_grooves = include_circlip_grooves);
} else if (part_mode == "fit_test_ring") {
    compliant_sleeve(od = lm_od, id = bore_d, length = 10.0,
                     teeth = n_teeth, tw = wall_t,
                     with_grooves = false);
} else if (part_mode == "scs_monolithic") {
    scs_monolithic_block();
} else if (part_mode == "scs_housing_shell") {
    scs_shell_for_insert();
}

// ==================== MODULES ====================

// 2D cross-section of a continuous-perimeter ribbed bushing sleeve
// Outer ring thickness = tw (= 2*wall_loops_per_side*extrusion_width)
// Radial tooth width   = tw (so slicer folds continuous perimeter loops into every tooth!)
module compliant_sleeve_2d(od, id, teeth, tw) {
    difference() {
        union() {
            // Outer annular wall of exact thickness tw
            difference() {
                circle(d = od);
                circle(d = max(id + 0.8, od - 2 * tw));
            }
            // Radial compliant teeth of exact width tw
            intersection() {
                circle(d = od - 0.01);
                for (i = [0 : teeth - 1]) {
                    rotate([0, 0, i * (360 / teeth)])
                        translate([od / 4, 0])
                            square([od / 2, tw], center = true);
                }
            }
        }
        // Central precision bore
        circle(d = id);
    }
}

module compliant_sleeve(od, id, length, teeth, tw, with_grooves = false) {
    difference() {
        linear_extrude(height = length, convexity = 6)
            compliant_sleeve_2d(od = od, id = id, teeth = teeth, tw = tw);

        // Bottom & top bore lead-in chamfers (prevents elephant's foot binding)
        if (bore_chamfer > 0) {
            translate([0, 0, -0.05])
                cylinder(d1 = id + 2 * bore_chamfer, d2 = id, h = chamfer_h + 0.05);
            translate([0, 0, length - chamfer_h])
                cylinder(d1 = id, d2 = id + 2 * bore_chamfer, h = chamfer_h + 0.05);
            // Slight outer edge chamfer for easy insertion into metal SCS block
            translate([0, 0, -0.05])
                difference() {
                    cylinder(d = od + 2, h = 0.85);
                    cylinder(d1 = od - 1.0, d2 = od + 0.2, h = 0.85);
                }
            translate([0, 0, length - 0.8])
                difference() {
                    cylinder(d = od + 2, h = 0.85);
                    cylinder(d1 = od + 0.2, d2 = od - 1.0, h = 0.85);
                }
        }

        // Optional external circlip grooves (LM-UU / LM-LUU standard)
        if (with_grooves) {
            for (z_g = [length/2 - groove_span/2, length/2 + groove_span/2 - groove_w]) {
                translate([0, 0, z_g])
                    difference() {
                        cylinder(d = od + 1, h = groove_w);
                        cylinder(d = groove_d, h = groove_w);
                    }
            }
        }
    }
}

// 2D cross-section of outer SCS block profile (bore at [0,0], base at Y = -h_axis, crown at Y = H - h_axis)
// Strictly respects exact W x H black-box outer envelope!
module scs_outer_2d() {
    step_h = 2.5;
    barrel_w = lm_od + 5.0;
    corner_r = 0.8;
    // Build exact W x H footprint with subtle stepped shoulder like aluminium SCS (within W x H)
    offset(r = corner_r) offset(delta = -corner_r)
    difference() {
        translate([-W/2, -h_axis])
            square([W, H]);
        // Cosmetic top shoulder steps (never exceeds W x H envelope; keeps >= 17 mm over mounting holes)
        translate([-W/2 - 1, (H - h_axis) - step_h])
            square([(W - barrel_w)/2 + 1, step_h + 1]);
        translate([barrel_w/2, (H - h_axis) - step_h])
            square([(W - barrel_w)/2 + 1, step_h + 1]);
    }
}

// Teardrop / standard horizontal mounting hole along +Y from base Y = -h_axis
// Using a small top-peak teardrop (45 deg) prevents sag when printing bore-vertical along Z!
module mounting_hole_y(x_pos, z_pos) {
    hole_depth = (fastener_style == "heatset") ? heatset_depth :
                 (fastener_style == "self_tap") ? ((screw_m == 4) ? 9.0 : 12.0) :
                 (nut_setback + nut_h + 3.5); // hex_nut: clears screw up to 10-12 mm safely

    hole_d = (fastener_style == "heatset") ? heatset_d :
             (fastener_style == "self_tap") ? self_tap_d :
             screw_clear_d;

    translate([x_pos, -h_axis - 0.1, z_pos]) {
        // Primary hole drilling +Y into block
        rotate([-90, 0, 0]) {
            cylinder(d = hole_d, h = hole_depth + 0.1);
            // 45-degree teardrop roof (along +Z in print orientation, which is -Y after rotate([-90,0,0]))
            // Wait: rotate([-90,0,0]) maps local +Y -> -Z, local -Y -> +Z!
            // So teardrop peak points toward local -Y (= world +Z, straight up during print!)
            linear_extrude(height = hole_depth + 0.1)
                polygon([
                    [-hole_d/2 * 0.707, -hole_d/2 * 0.707],
                    [ 0,                -hole_d/2 * 1.18],
                    [ hole_d/2 * 0.707, -hole_d/2 * 0.707]
                ]);
        }

        // Captive hex nut side-insertion slot (enters from outer +-X side face, completely inside block!)
        if (fastener_style == "hex_nut") {
            side_sign = (x_pos >= 0) ? 1 : -1;
            slot_len  = (W/2 - abs(x_pos)) + 2.0; // exits cleanly through side face +-W/2
            translate([0, nut_setback + 0.1, 0]) {
                // Hex nut seat (flat faces parallel to Z so nut cannot spin under torque)
                rotate([-90, 0, 0])
                    cylinder(d = nut_af / cos(30), h = nut_h, $fn = 6);
                // Side slide-in slot from outer X edge
                translate([side_sign * slot_len/2, nut_h/2, 0])
                    cube([slot_len, nut_h, nut_af], center = true);
            }
        }
    }
}

// 1-Piece Monolithic Printable SCS Block with Integrated Continuous-Perimeter Compliant Teeth
module scs_monolithic_block() {
    // Inner scalloped cavity radius so teeth have exact depth & continuous wall loops
    // Pocket OD = lm_od (same envelope as LM-UU inside metal block), wall behind teeth blends solidly into SCS body
    tooth_root_d = max(bore_d + 2.4, lm_od - 2 * wall_t + 0.8);
    // Keep thin outer compliance ring connected to SCS body via bridges, OR direct scalloped bore:
    // Direct scalloped bore with exact tooth width = tw guarantees continuous folded inner perimeters
    // around every single tooth while keeping 100% rigid outer structural bond to the SCS mounting block!
    difference() {
        linear_extrude(height = L, convexity = 8) {
            difference() {
                scs_outer_2d();
                // Subtract tooth root cavity
                circle(d = tooth_root_d);
            }
            // Add back inward compliant teeth of exact width = wall_t, bored to bore_d
            difference() {
                intersection() {
                    circle(d = tooth_root_d + 1.0);
                    for (i = [0 : n_teeth - 1]) {
                        rotate([0, 0, i * (360 / n_teeth)])
                            translate([tooth_root_d / 4, 0])
                                square([tooth_root_d / 2 + 1.0, wall_t], center = true);
                    }
                }
                circle(d = bore_d);
            }
        }

        // Bore entry chamfers on bottom (Z=0) and top (Z=L) — eliminates elephant's foot!
        if (bore_chamfer > 0) {
            translate([0, 0, -0.05])
                cylinder(d1 = bore_d + 2 * bore_chamfer, d2 = bore_d, h = chamfer_h + 0.05);
            translate([0, 0, L - chamfer_h])
                cylinder(d1 = bore_d, d2 = bore_d + 2 * bore_chamfer, h = chamfer_h + 0.05);
        }

        // 4 Standard SCS Mounting Holes at X = +-B/2, Z = L/2 +- C/2 (drilling +Y from base Y = -h_axis)
        for (sx = [-1, 1], sz = [-1, 1]) {
            mounting_hole_y(sx * B_pitch / 2, L / 2 + sz * C_pitch / 2);
        }
    }
}

// 2-Piece Outer SCS Shell (accepts press-fit insert_sleeve OR standard metal LM-UU bearing)
module scs_shell_for_insert() {
    insert_bore_d = lm_od + 2 * shell_press_clearance;
    lip_h = 1.6;
    lip_d = lm_od - 1.6; // axial retaining lip at both ends (or press-through from one side with snap lip)
    difference() {
        linear_extrude(height = L, convexity = 6)
            difference() {
                scs_outer_2d();
                circle(d = insert_bore_d);
            }

        // 4 Standard SCS Mounting Holes
        for (sx = [-1, 1], sz = [-1, 1]) {
            mounting_hole_y(sx * B_pitch / 2, L / 2 + sz * C_pitch / 2);
        }
    }
    // Bottom retaining shoulder (Z = 0..lip_h) so sleeve seats at exact axial datum
    linear_extrude(height = lip_h, convexity = 4)
        difference() {
            circle(d = insert_bore_d + 0.4);
            circle(d = max(rod_d + 2.0, lip_d));
        }
}
