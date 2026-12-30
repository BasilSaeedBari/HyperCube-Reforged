// ============================================================
// Parametric Smooth-Rod Microswitch Endstop Holder
// Reconstructed from STL (exact match at rod_d = 10 mm)
// Fits standard 12.8 x 5.8 x 6.5 mm subminiature microswitches
// ============================================================

/* [Rod Selection] */
// Smooth rod diameter (mm)
rod_d = 10; // [8, 10, 12]

// Bore clearance added to rod_d (0.1 matches original STL; use 0.2 if tight)
rod_clearance = 0.10; // [0.00:0.05:0.40]

// Clip jaw opening as a fraction of rod_d (0.90 = 9.0 mm opening on 10 mm rod)
clip_open_ratio = 0.90; // [0.85:0.01:0.95]

/* [Microswitch Pocket (Fixed for same switch)] */
// Upper pocket width for 12.8 mm switch body
switch_w = 13.20;
// Upper pocket depth for 5.8 mm switch body thickness
switch_d = 6.20;
// Upper pocket height (from Z-shelf to top face)
switch_h = 6.00;

/* [Body & Print Tuning] */
// Total part height (mm)
part_height = 14.00;
// Wall thickness between rod bore and switch pocket (0.50 matches STL)
rod_to_switch_wall = 0.50;
// Rear wall thickness behind switch pocket
back_wall = 2.25;
// Minimum side wall around switch pocket (keeps 8/10 mm versions at 18 mm wide)
side_wall_min = 2.40;
// Side arm wall thickness around rod (scales 12 mm version to 20 mm wide)
clip_wall = 3.95;
// Straight jaw lead-in depth past the clip lip
jaw_lead_in = 1.20;
// Outer corner radius on clip jaws
front_r = 3.00;
// Rear 45-deg corner chamfer & corner fillet radius
back_chamfer = 2.00;
back_fillet = 1.00;

/* [Internal Wire & Pin Cavity] */
// Width of lower wire cavity and rear wire-exit arch
wire_cav_w = 11.00;
// Width of middle pin clearance slot (for outer C / NC solder pins)
pin_slot_w = 12.00;
// Rear vertical flex/wire slit width
slit_w = 2.00;
// Top/bottom entry fillet on rear vertical slit
slit_r = 1.00;
// Top corner radius of rear wire-exit arch
arch_r = 3.00;

/* [Resolution] */
$fn = 64;

// --- Derived Dimensions ---
eps = 0.02;

rod_r         = (rod_d + rod_clearance) / 2;
clip_open     = rod_d * clip_open_ratio;
y_clip_lip    = -sqrt(rod_r * rod_r - pow(clip_open / 2, 2));
jaw_y         = y_clip_lip - jaw_lead_in;

body_w        = max(switch_w + 2 * side_wall_min, rod_d + rod_clearance + 2 * clip_wall);
half_w        = body_w / 2;

y_pocket_front = rod_r + rod_to_switch_wall;
y_pocket_back  = y_pocket_front + switch_d;
y_back         = y_pocket_back + back_wall;

// Internal Z landmarks (centered around Z = 0, then shifted to sit on Z = 0)
z_top         =  part_height / 2;       // +7.0
z_bot         = -part_height / 2;       // -7.0
z_shelf       =  z_top - switch_h;      // +1.0
z_pin_bot     = -3.0;                   // Bottom of 12 mm pin clearance slot
z_cav_fillet  = -4.0;                   // Start of R=1.0 lower wire cavity fillet
z_cav_step    = -5.0;                   // Bottom of R=1.0 lower wire cavity fillet
z_arch_top    = -3.0;                   // Top of rear wire-exit arch
z_slit_bot    =  z_arch_top + slit_r;   // -2.0
z_slit_top    =  z_top - slit_r;        // +6.0

// --- Main Part (placed flat on Z = 0 build plate) ---
translate([0, 0, z_top])
    endstop_holder();

// ============================================================
// Modules
// ============================================================

module endstop_holder() {
    difference() {
        // 1. Solid outer body
        translate([0, 0, z_bot])
            linear_extrude(height = part_height)
                outer_profile_2d();

        // 2. Smooth-rod bore and front C-clip snap opening
        translate([0, 0, z_bot - eps])
            linear_extrude(height = part_height + 2 * eps)
                rod_cutout_2d();

        // 3. Upper microswitch body pocket (Z = +1.0 to +7.0)
        translate([-switch_w / 2, y_pocket_front, z_shelf])
            cube([switch_w, switch_d, switch_h + eps]);

        // 4. Middle pin clearance cavity with R=1.0 blend (Z = -3.866 to +1.0)
        pin_clearance_cutout();

        // 5. Lower wire cavity and bottom through-opening (Z = -7.0 to +1.0)
        lower_wire_cavity();

        // 6. Rear wall vertical flex/wire slit + lower wire-exit arch
        back_wall_cutout();
    }
}

module outer_profile_2d() {
    y_join = max(0, jaw_y + front_r + 0.1);

    // Front clip section with R=3.0 jaw corners
    hull() {
        translate([-(half_w - front_r), jaw_y + front_r]) circle(r = front_r);
        translate([ (half_w - front_r), jaw_y + front_r]) circle(r = front_r);
        translate([-half_w, y_join]) square([body_w, 0.02]);
    }

    // Rear switch-box section with 2.0 mm 45-deg chamfers & R=1.0 fillets
    intersection() {
        offset(r = back_fillet) offset(delta = -back_fillet)
            polygon(points = [
                [-half_w,                y_join - 5],
                [ half_w,                y_join - 5],
                [ half_w,                y_back - back_chamfer],
                [ half_w - back_chamfer, y_back],
                [-half_w + back_chamfer, y_back],
                [-half_w,                y_back - back_chamfer]
            ]);
        translate([-half_w - 1, y_join - 0.01])
            square([body_w + 2, y_back - y_join + 2]);
    }
}

module rod_cutout_2d() {
    circle(r = rod_r);
    translate([-clip_open / 2, jaw_y - 1])
        square([clip_open, -jaw_y + 1]);
}

module pin_clearance_cutout() {
    r_blend     = 1.0;
    y_pin_front = y_pocket_front + 2.50;           // 8.05 on 10 mm rod
    y_arc_start = y_pin_front - r_blend * sin(60); // 7.184 on 10 mm rod
    z_arc_bot   = z_pin_bot   - r_blend * sin(60); // -3.866
    x_cyl       = wire_cav_w / 2 + r_blend;        // 6.5

    difference() {
        translate([-pin_slot_w / 2, y_arc_start, z_arc_bot])
            cube([pin_slot_w, y_pocket_back - y_arc_start, z_shelf - z_arc_bot + eps]);

        for (s = [-1, 1]) {
            // Vertical R=1.0 blend into XY front step
            translate([s * x_cyl, y_arc_start, z_arc_bot - 1])
                cylinder(r = r_blend, h = z_shelf - z_arc_bot + 2);
            // Horizontal R=1.0 blend into XZ bottom step
            translate([s * x_cyl, y_arc_start - 1, z_arc_bot])
                rotate([-90, 0, 0])
                    cylinder(r = r_blend, h = y_pocket_back - y_arc_start + 2);
        }
    }
}

module lower_wire_cavity() {
    r_f = 1.0;

    // Upper wire cavity (Z = -4.0 to +1.0)
    translate([-wire_cav_w / 2, y_pocket_front, z_cav_fillet])
        cube([wire_cav_w, y_pocket_back - y_pocket_front, z_shelf - z_cav_fillet + eps]);

    // R=1.0 curved bottom-front transition (Z = -5.0 to -4.0)
    hull() {
        for (a = [0 : 15 : 90]) {
            inset = r_f * (1 - cos(a));
            z_cur = z_cav_fillet - r_f * sin(a);
            w_cur = wire_cav_w - 2 * inset;
            y_cur = y_pocket_front + inset;
            translate([-w_cur / 2, y_cur, z_cur])
                cube([w_cur, (y_pocket_front + 2.0) - y_cur + eps, 0.02]);
        }
    }

    // Bottom through-opening with R=1.0 front corners (Z = -7.0 to -4.0)
    translate([0, 0, z_bot - eps])
        linear_extrude(height = (z_cav_fillet - z_bot) + 2 * eps)
            hull() {
                translate([-(wire_cav_w / 2 - r_f), y_pocket_front + 2.0 + r_f]) circle(r = r_f);
                translate([ (wire_cav_w / 2 - r_f), y_pocket_front + 2.0 + r_f]) circle(r = r_f);
                translate([-wire_cav_w / 2, y_pocket_back - 0.02]) square([wire_cav_w, 0.02]);
            }
}

module back_wall_cutout() {
    translate([0, y_back + eps, 0])
        rotate([90, 0, 0])
            linear_extrude(height = back_wall + 2 * eps)
                back_wall_cutout_2d();
}

module back_wall_cutout_2d() {
    // 1. Vertical flex/wire slit (2.0 mm wide, Z = -2.0 to +6.0)
    translate([-slit_w / 2, z_slit_bot])
        square([slit_w, z_slit_top - z_slit_bot]);

    // 2. Top R=1.0 flared slit entrance (Z = +6.0 to +7.0)
    difference() {
        translate([-(slit_w / 2 + slit_r), z_slit_top - eps])
            square([slit_w + 2 * slit_r, (z_top - z_slit_top) + 2 * eps]);
        for (s = [-1, 1])
            translate([s * (slit_w / 2 + slit_r), z_slit_top])
                circle(r = slit_r);
    }

    // 3. Bottom R=1.0 flared slit transition (Z = -3.0 to -2.0)
    difference() {
        translate([-(slit_w / 2 + slit_r), z_arch_top - eps])
            square([slit_w + 2 * slit_r, (z_slit_bot - z_arch_top) + 2 * eps]);
        for (s = [-1, 1])
            translate([s * (slit_w / 2 + slit_r), z_slit_bot])
                circle(r = slit_r);
    }

    // 4. Lower wire-exit arch (11.0 mm wide, R=3.0 top corners, Z = -7.0 to -3.0)
    hull() {
        for (s = [-1, 1])
            translate([s * (wire_cav_w / 2 - arch_r), z_arch_top - arch_r])
                circle(r = arch_r);
        translate([-wire_cav_w / 2, z_bot - eps])
            square([wire_cav_w, (z_arch_top - arch_r) - (z_bot - eps)]);
    }
}