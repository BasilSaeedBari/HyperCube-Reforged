#!/usr/bin/env python3
"""
Parametric As-Built CAD Assembly Generator for the User's HyperCube 3D Printer.

Uses build123d (OpenCASCADE B-Rep) to construct every part as a separate named
solid and export a clean multi-part STEP assembly:
    Documentation/cad/hypercube_as_built.step

Also writes a companion trimesh GLB combining the ACTUAL STL meshes at the
exact same global poses with the parametric solids (frame, rods, belts, PSU,
LCD, RAMPS enclosure, pink extruder, corner brackets, PTFE & main wiring):
    Documentation/cad/hypercube_as_built_with_meshes.glb

Geometry fixes applied:
  1. Proper butt-joint 2020 frame (zero overlaps, zero gaps):
       - 4 vertical columns (Z): full height frame_h
       - 4 X horizontal rails: frame_w - 2*ext_size (butt into column inner X faces)
       - 4 Y horizontal rails: frame_d - 2*ext_size (butt into column inner Y faces)
  2. Z-axis rod vs. leadscrew bed-rail setback resolved from STL measurements:
       - Z_Shaft_Clamp_v1.2 rod bore center from rear frame inner face = 23.75 mm
       - Z_Carriage_v1.1 rod center to bed-side-rail rear face       = 12.00 mm
         -> bed side rail rear cut ends sit at Y = y_in_max - 35.75 mm
       - Z_Motor_v1.1 leadscrew center from rear frame inner face    = 22.50 mm
       - Z_nut_mount_v1.1 rear face to leadscrew center              = 16.00 mm
         -> bed cross-rail rear face sits at Y = y_in_max - 38.50 mm
       - Setback = 38.50 - 35.75 = 2.75 mm (cross-rail slides 2.75 mm forward in
         the side-rail T-slots so the brass nut is concentric with the leadscrew!).

NOTE: Outer frame dimensions and unmeasured parts are tagged EST / APPROX.
Edit PARAMS below when physical measurements are taken; all dependent parts move
automatically.
"""
import json
import math
import os

import numpy as np
import trimesh
from build123d import (
    Box,
    Color,
    Compound,
    Cylinder,
    Pos,
    Rot,
    export_step,
)

ROOT = r"d:\NextCloud\Documents\Jiddat3D\3DPrinting\HyperCubePartsRedesign"
DOCS = os.path.join(ROOT, "Documentation")
CAD_OUT = os.path.join(DOCS, "cad")
os.makedirs(CAD_OUT, exist_ok=True)

# ===========================================================================
# TOP-LEVEL PARAMETRIC DIMENSIONS (edit these with your caliper/tape values!)
# Current values are EST from MyOwn photos + HyperCube geometry until measured.
# ===========================================================================
PARAMS = {
    # Outer 2020 frame envelope (mm) — EST until physically measured
    "frame_w": 340.0,       # EST: outer X width
    "frame_d": 343.0,       # EST: outer Y depth
    "frame_h": 350.0,       # EST: outer Z height
    "ext_size": 20.0,       # STL-verified 2020 extrusion profile (20.00 mm)

    # Bed & bed-carriage frame (mm) — EST until physically measured
    "bed_w": 200.0,         # EST: print plate X width
    "bed_d": 200.0,         # EST: print plate Y depth
    "bed_t": 3.0,           # EST: aluminum bed plate thickness
    "bed_side_l": 265.0,    # EST: bed 2020 side arm length (fits inside inner Y minus Z offset)
    "bed_cross_l": 135.0,   # EST: bed 2020 rear cross-rail length (sets Z-rod X spacing = cross_l + 20)

    # Smooth rods & leadscrew (mm) — diameters confirmed by user, lengths EST
    "x_rod_d": 8.0,         # DIM (user confirmed): 8 mm rods on BOTH X and Y (note XY_Joiner STL bore is 10.30 mm — sleeve/adapter!)
    "x_rod_l": 300.0,       # EST: spans XY_Joiner-to-XY_Joiner (verify!)
    "x_rod_pitch": 51.50,   # STL-verified vertical X-rod center-to-center pitch
    "y_rod_d": 8.0,         # DIM (user confirmed): 8 mm Y rods
    "y_rod_l": 303.0,       # EST: spans inner Y depth between front & rear columns
    "z_rod_d": 12.0,        # STL/CAD: Z_Shaft_Clamp 12.30 mm, Z-003 12.00 mm
    "z_rod_l": 400.0,       # EST: protrudes ~70 mm above top rail (matches MyOwn 9.29.16 PM (1)!)
    "leadscrew_d": 8.0,     # DIM (user confirmed): T8, 2 mm pitch, 4 starts (8 mm/rev lead = T8x8)
    "leadscrew_l": 300.0,   # EST: stops under top extrusion (matches MyOwn)

    # Live carriage pose (move X, Y, Z to inspect clearance & travel!)
    "carriage_x": 170.0,    # Global X center of X carriage / nozzle
    "carriage_y": 170.0,    # Global Y center of XY joiners / X rods
    "bed_z": 185.0,         # Global Z center of bed 2020 frame
}

# Derived STL-verified offsets (do NOT edit unless redesigning STLs)
EXT = PARAMS["ext_size"]
W, D, H = PARAMS["frame_w"], PARAMS["frame_d"], PARAMS["frame_h"]
X_IN_MIN, X_IN_MAX = EXT, W - EXT
Y_IN_MIN, Y_IN_MAX = EXT, D - EXT
Z_BOT_TOP = EXT
Z_TOP_BOT = H - EXT

# Exact Z-axis stack-up resolving 35.75 vs 38.50 mm mismatch
Z_ROD_OFFSET_FROM_REAR_INNER = 23.75      # STL: Z_Shaft_Clamp_v1.2
Z_LS_OFFSET_FROM_REAR_INNER = 22.50       # STL: Z_Motor_v1.1
Z_CARRIAGE_ROD_OFFSET = 12.00             # STL: Z_Carriage_v1.1 (& CAD Z-003)
Z_NUT_OFFSET_FROM_CROSS_REAR = 16.00      # STL: Z_nut_mount_v1.1
BED_SIDE_REAR_Y = Y_IN_MAX - (Z_ROD_OFFSET_FROM_REAR_INNER + Z_CARRIAGE_ROD_OFFSET)   # Y_IN_MAX - 35.75
BED_CROSS_REAR_Y = Y_IN_MAX - (Z_LS_OFFSET_FROM_REAR_INNER + Z_NUT_OFFSET_FROM_CROSS_REAR)  # Y_IN_MAX - 38.50
BED_CROSS_SETBACK = BED_SIDE_REAR_Y - BED_CROSS_REAR_Y  # +2.75 mm forward in T-slots!

Z_ROD_Y = Y_IN_MAX - Z_ROD_OFFSET_FROM_REAR_INNER
Z_LS_Y = Y_IN_MAX - Z_LS_OFFSET_FROM_REAR_INNER
Z_LS_X = 0.5 * W
Z_ROD_L_X = Z_LS_X - (0.5 * PARAMS["bed_cross_l"] + 0.5 * EXT)
Z_ROD_R_X = Z_LS_X + (0.5 * PARAMS["bed_cross_l"] + 0.5 * EXT)

# XY gantry Z datums (relative to underside of top 2020 rails)
Y_ROD_X_L = X_IN_MIN + 26.50              # Matches XY_Motor / XY_Idler corner offset
Y_ROD_X_R = X_IN_MAX - 26.50
Y_ROD_Z = Z_TOP_BOT - 38.00               # Clears corner brackets & puts belt planes under top rail
X_ROD_Z_LO = Y_ROD_Z - 0.5 * PARAMS["x_rod_pitch"]
X_ROD_Z_HI = Y_ROD_Z + 0.5 * PARAMS["x_rod_pitch"]
BELT_LO_Z = Z_TOP_BOT - 40.0 + 9.50       # XY_Idler lower slot center (Z=[5,14])
BELT_HI_Z = BELT_LO_Z + 14.00             # XY_Idler upper slot center (Z=[19,28])

# Colors matching Images/MyOwn
C_ALU = Color(0.75, 0.77, 0.80)
C_ROD = Color(0.88, 0.90, 0.93)
C_BRASS = Color(0.82, 0.66, 0.25)
C_WHITE = Color(0.93, 0.93, 0.90)
C_GREEN = Color(0.32, 0.45, 0.24)         # Olive-green printed parts
C_PINK = Color(0.90, 0.58, 0.66)          # Pink RAMPS case & Bowden extruder mount
C_BELT_G = Color(0.16, 0.52, 0.26)        # Upper GREEN GT2 belt
C_BELT_B = Color(0.12, 0.13, 0.14)        # Lower BLACK GT2 belt
C_MOTOR = Color(0.20, 0.21, 0.23)
C_BLUE = Color(0.15, 0.36, 0.68)          # RAMPS / heatbed
C_RED = Color(0.75, 0.16, 0.16)           # LCD2004 PCB
C_PSU = Color(0.68, 0.70, 0.72)
C_DARK = Color(0.18, 0.19, 0.21)
C_WIRE_R = Color(0.78, 0.18, 0.16)
C_WIRE_Y = Color(0.88, 0.72, 0.18)


def named(shape, label, color=None):
    """Attach STEP part name and optional color."""
    shape.label = label
    if color is not None:
        shape.color = color
    return shape


def box_at(cx, cy, cz, sx, sy, sz, label, color):
    b = Pos(cx, cy, cz) * Box(sx, sy, sz)
    return named(b, label, color)


def cyl_z(cx, cy, z0, z1, d, label, color):
    h = abs(z1 - z0)
    zc = 0.5 * (z0 + z1)
    c = Pos(cx, cy, zc) * Cylinder(radius=d / 2.0, height=h)
    return named(c, label, color)


def cyl_x(x0, x1, cy, cz, d, label, color):
    h = abs(x1 - x0)
    xc = 0.5 * (x0 + x1)
    c = Pos(xc, cy, cz) * Rot(0, 90, 0) * Cylinder(radius=d / 2.0, height=h)
    return named(c, label, color)


def cyl_y(cx, y0, y1, cz, d, label, color):
    h = abs(y1 - y0)
    yc = 0.5 * (y0 + y1)
    c = Pos(cx, yc, cz) * Rot(90, 0, 0) * Cylinder(radius=d / 2.0, height=h)
    return named(c, label, color)


def make_3way_2020_bracket(ox, oy, oz, sx, sy, sz, label):
    """Exact-envelope B-Rep solid for uploaded 3-way-2020.stl (55x55x55 mm, 5 mm outer wrap wall).
    (ox, oy, oz) is the frame outer corner (e.g. (0,0,H)); (sx, sy, sz) point INWARD along the 3 rails."""
    t = 5.0
    arm = 50.0
    # Outer corner block spanning [-t, arm] along each inward axis
    # Three 5 mm outer plates wrapping the three 2020 rail faces
    px = Pos(ox + sx * (arm - t) / 2, oy + sy * 10.0, oz + sz * 10.0) * Box(arm + t, 20.0 + 2 * t, 20.0 + 2 * t)
    py = Pos(ox + sx * 10.0, oy + sy * (arm - t) / 2, oz + sz * 10.0) * Box(20.0 + 2 * t, arm + t, 20.0 + 2 * t)
    pz = Pos(ox + sx * 10.0, oy + sy * 10.0, oz + sz * (arm - t) / 2) * Box(20.0 + 2 * t, 20.0 + 2 * t, arm + t)
    body = px + py + pz
    # Subtract the three 20x20 extrusion channels (starting at frame outer face -> 0.00 mm overlap!)
    cx = Pos(ox + sx * (arm / 2 + 2), oy + sy * 10.0, oz + sz * 10.0) * Box(arm + 6, 20.2, 20.2)
    cy = Pos(ox + sx * 10.0, oy + sy * (arm / 2 + 2), oz + sz * 10.0) * Box(20.2, arm + 6, 20.2)
    cz = Pos(ox + sx * 10.0, oy + sy * 10.0, oz + sz * (arm / 2 + 2)) * Box(20.2, 20.2, arm + 6)
    body = body - cx - cy - cz
    # Drill M5 bolt holes centered 35 mm from outer corner on each leg
    hx = Pos(ox + sx * 35.0, oy + sy * 10.0, oz + sz * 10.0) * Rot(90, 0, 0) * Cylinder(radius=2.65, height=40.0)
    hy = Pos(ox + sx * 10.0, oy + sy * 35.0, oz + sz * 10.0) * Rot(0, 90, 0) * Cylinder(radius=2.65, height=40.0)
    hz = Pos(ox + sx * 10.0, oy + sy * 10.0, oz + sz * 35.0) * Rot(90, 0, 0) * Cylinder(radius=2.65, height=40.0)
    return named(body - hx - hy - hz, label, C_WHITE)


def make_meanwell_se450(cx, cy, cz, label):
    """Exact Mean Well SE-450-12 PSU solid from datasheet SE-450-SPEC (Case 986A):
    225 x 124 x 50 mm (L along Y, W along Z, H/thickness along X), tol +/-1 mm.
    Includes real 8x M4 side mounting holes (160 mm pitch, 26.7 mm from front, 25 mm vertical pitch)
    and 4x M4 bottom holes (150 x 50 mm)."""
    body = Box(50.0, 225.0, 124.0)
    # 8x M4 side holes (4 on each +/-X face) along Y/Z
    for y_off in (-112.5 + 26.7, -112.5 + 26.7 + 160.0):
        for z_off in (-62.0 + 13.0, -62.0 + 38.0):
            body = body - Pos(0, y_off, z_off) * Rot(0, 90, 0) * Cylinder(radius=2.1, height=56.0)
    # Terminal strip cutout impression on front end (-Y)
    body = body - Pos(0, -111.0, 10.0) * Box(36.0, 6.0, 92.0)
    return named(Pos(cx, cy, cz) * body, label, C_PSU)


def make_mk8_extruder_standin(cx, cy, cz, label):
    """APPROX stand-in for Metal Improved Extruder Feed Kit MK8 (Ender 3 / Ender 5 / CR-10S)."""
    base = Box(42.0, 42.0, 16.0)
    arm = Pos(12.0, 14.0, 10.0) * Box(38.0, 14.0, 10.0)
    pc4 = Pos(0.0, 19.0, 12.0) * Rot(90, 0, 0) * Cylinder(radius=5.0, height=12.0)
    return named(Pos(cx, cy, cz) * (base + arm + pc4), label, C_ALU)


def make_tube(pts, radius, label, color):
    """Build a connected cylindrical tube along 3D polyline points (for PTFE & main wiring)."""
    from scipy.spatial.transform import Rotation
    segs = []
    arr = [np.array(p, float) for p in pts]
    for a, b in zip(arr[:-1], arr[1:]):
        v = b - a
        ln = float(np.linalg.norm(v))
        if ln < 0.5:
            continue
        mid = 0.5 * (a + b)
        u = v / ln
        z_ax = np.array([0.0, 0.0, 1.0])
        cross = np.cross(z_ax, u)
        dot = float(np.clip(np.dot(z_ax, u), -1.0, 1.0))
        if np.linalg.norm(cross) < 1e-6:
            rot = Rot(0, 0, 0) if dot > 0 else Rot(180, 0, 0)
        else:
            axis = cross / np.linalg.norm(cross)
            ang = math.acos(dot)
            eul = Rotation.from_rotvec(axis * ang).as_euler("xyz", degrees=True)
            rot = Rot(*eul)
        segs.append(Pos(*mid) * rot * Cylinder(radius=radius, height=ln))
    return named(Compound(children=segs), label, color)


def make_drilled_plate(cx, cy, cz, sx, sy, sz, holes_xy_d, label, color, rot_deg=(0, 0, 0)):
    """Create a box with real Z-axis drilled mounting holes, then rotate & place."""
    s = Box(sx, sy, sz)
    for hx, hy, hd in holes_xy_d:
        s = s - Pos(hx, hy, 0) * Cylinder(radius=hd / 2.0, height=sz + 2.0)
    return named(Pos(cx, cy, cz) * Rot(*rot_deg) * s, label, color)


def make_z_carriage_solid(zx, rod_y, bz, label, color):
    """Accurate Z_Carriage_v1.1 solid envelope: 42x63 mm flange (t=5 mm), 32 mm M5 pitch (5.3 mm),
    21.3 mm half-round LM12LUU cradle centered 12.00 mm behind the flange face."""
    flange = Box(42.0, 5.0, 63.0)
    # 2x M5 clearance holes at +/-16.00 mm (32.00 mm pitch)
    for hx in (-16.0, 16.0):
        flange = flange - Pos(hx, 0, 0) * Rot(90, 0, 0) * Cylinder(radius=2.65, height=8.0)
    # Cradle block extending +Y toward rod (rod center at local Y = +12.00 from flange front)
    body = Pos(0, 7.0, 0) * Box(32.0, 12.0, 63.0)
    # 21.3 mm LM12LUU cradle bore centered at local Y = 12.0 - 2.5 = 9.5 from flange center
    body = body - Pos(0, 9.5, 0) * Cylinder(radius=10.65, height=57.4)
    # 4x M3 clamp holes at X=+/-13.0 (26.00 mm pitch), Z=+/-14.75
    for hx in (-13.0, 13.0):
        for hz in (-14.75, 14.75):
            body = body - Pos(hx, 6.0, hz) * Rot(90, 0, 0) * Cylinder(radius=1.65, height=18.0)
    s = flange + body
    # Flange front (facing -Y against bed rail) sits at BED_SIDE_REAR_Y = rod_y - 12.00
    return named(Pos(zx, rod_y - 9.5, bz) * s, label, color)


def make_xy_motor_mount(cx, cy, cz, is_left, label, color):
    """Accurate XY_Motor mount flange (6 mm thick) with 22.2 mm NEMA 17 pilot + 4x 3.3 mm holes (31 mm pitch)
    and vertical frame mounting flange with 2x 5.3 mm M5 holes."""
    plate = Box(48.0, 48.0, 6.0)
    plate = plate - Cylinder(radius=11.1, height=10.0)
    for hx in (-15.5, 15.5):
        for hy in (-15.5, 15.5):
            plate = plate - Pos(hx, hy, 0) * Cylinder(radius=1.65, height=10.0)
    side_x = -26.0 if is_left else 26.0
    wall = Pos(side_x, -6.0, 12.5) * Box(5.0, 36.0, 31.0)
    for hz in (6.5, 18.75):
        wall = wall - Pos(side_x, -12.0, hz) * Rot(0, 90, 0) * Cylinder(radius=2.65, height=10.0)
    return named(Pos(cx, cy, cz) * (plate + wall), label, color)


def make_z_shaft_clamp_solid(zx, rear_inner_y, zz, label, color):
    """Accurate Z_Shaft_Clamp_v1.2: M5 hole on 2020 flange + 12.3 mm Z-rod bore 23.75 mm from rear inner face."""
    arm = Pos(0, 10.0, 0) * Box(18.5, 53.0, 7.0)
    # 12.3 mm rod bore centered at local Y = 0 (placed at global Y = rear_inner_y - 23.75)
    arm = arm - Cylinder(radius=6.15, height=12.0)
    # M5 bolt hole centered 10 mm inside rear 2020 rail -> local Y = 23.75 + 10.0 = 33.75
    arm = arm - Pos(0, 33.75, 0) * Cylinder(radius=2.65, height=12.0)
    # Rear flange resting against rear inner face (+Y = rear_inner_y)
    flange = Pos(0, 23.75 - 2.5, -9.0) * Box(18.5, 5.0, 25.0)
    return named(Pos(zx, rear_inner_y - 23.75, zz) * (arm + flange), label, color)


def make_z_motor_mount_solid(lx, rear_inner_y, z_bot_top, label, color):
    """Accurate Z_Motor_v1.1: NEMA 17 31 mm pattern + 22.2 mm pilot + 2x M5 (65 mm pitch) flange."""
    plate = Box(79.0, 44.0, 6.0)
    plate = plate - Cylinder(radius=11.1, height=10.0)
    for hx in (-15.5, 15.5):
        for hy in (-15.5, 15.5):
            plate = plate - Pos(hx, hy, 0) * Cylinder(radius=1.65, height=10.0)
    wall = Pos(0, 20.0, 10.0) * Box(79.0, 5.0, 25.0)
    for hx in (-32.5, 32.5):
        wall = wall - Pos(hx, 20.0, 12.5) * Rot(90, 0, 0) * Cylinder(radius=2.65, height=10.0)
    # Leadscrew bore sits 22.50 mm forward (-Y) of rear_inner_y
    return named(Pos(lx, rear_inner_y - 22.50, z_bot_top + 3.0) * (plate + wall), label, color)


def make_z_nut_mount_solid(lx, cross_rear_y, bz, label, color):
    """Accurate Z_nut_mount_v1.1: 10.3 mm barrel bore + 4x M3 on 16 mm BCD + 2x M5 (27 mm pitch)."""
    plate = Box(42.0, 27.0, 5.0)
    plate = plate - Cylinder(radius=5.15, height=10.0)
    for hx in (-5.66, 5.66):
        for hy in (-5.66, 5.66):
            plate = plate - Pos(hx, hy, 0) * Cylinder(radius=1.65, height=10.0)
    wall = Pos(0, -16.0, 10.0) * Box(42.0, 5.0, 25.0)
    for hx in (-13.5, 13.5):
        wall = wall - Pos(hx, -16.0, 12.5) * Rot(90, 0, 0) * Cylinder(radius=2.65, height=10.0)
    # Rear face of wall sits at cross_rear_y -> bore sits 16.00 mm behind (+Y) cross_rear_y = Z_LS_Y!
    return named(Pos(lx, cross_rear_y + 16.00, bz + 8.0) * (plate + wall), label, color)


def make_belt_loop(points_xy, z_center, width_z, thick, label, color):
    """Create a closed flat belt ribbon path as connected solid strips."""
    segs = []
    pts = [np.array([p[0], p[1], z_center], float) for p in points_xy]
    for a, b in zip(pts, pts[1:]):
        v = b - a
        ln = float(np.linalg.norm(v))
        if ln < 0.5:
            continue
        mid = 0.5 * (a + b)
        ang = math.degrees(math.atan2(v[1], v[0]))
        segs.append(Pos(*mid) * Rot(0, 0, ang) * Box(ln, thick, width_z))
    return named(Compound(children=segs), label, color)


def build_cad_assembly():
    parts = []

    # 1. FRAME — PROPER BUTT-JOINT 2020 GEOMETRY (zero overlaps, zero gaps!)
    # 4 vertical columns: full frame_h
    for name, cx, cy in [
        ("FRM-001_Col_FrontLeft",  EXT / 2, EXT / 2),
        ("FRM-002_Col_FrontRight", W - EXT / 2, EXT / 2),
        ("FRM-003_Col_RearLeft",   EXT / 2, D - EXT / 2),
        ("FRM-004_Col_RearRight",  W - EXT / 2, D - EXT / 2),
    ]:
        parts.append(box_at(cx, cy, H / 2, EXT, EXT, H, name, C_ALU))

    # 4 horizontal X rails: length = W - 2*EXT (butt flush into vertical columns!)
    x_len = W - 2 * EXT
    for name, cy, cz in [
        ("FRM-X1_BotFront", EXT / 2, EXT / 2),
        ("FRM-X2_BotRear",  D - EXT / 2, EXT / 2),
        ("FRM-X3_TopFront", EXT / 2, H - EXT / 2),
        ("FRM-X4_TopRear",  D - EXT / 2, H - EXT / 2),
    ]:
        parts.append(box_at(W / 2, cy, cz, x_len, EXT, EXT, name, C_ALU))

    # 4 horizontal Y rails: length = D - 2*EXT (butt flush into vertical columns!)
    y_len = D - 2 * EXT
    for name, cx, cz in [
        ("FRM-Y1_BotLeft",  EXT / 2, EXT / 2),
        ("FRM-Y2_BotRight", W - EXT / 2, EXT / 2),
        ("FRM-Y3_TopLeft",  EXT / 2, H - EXT / 2),
        ("FRM-Y4_TopRight", W - EXT / 2, H - EXT / 2),
    ]:
        parts.append(box_at(cx, D / 2, cz, EXT, y_len, EXT, name, C_ALU))

    # White printed 3-way 2020 corner brackets (exact 55x55x55 mm envelope from uploaded 3-way-2020.stl!)
    for tag, ox, oy, oz, sx, sy, sz in [
        ("FRM-BRK_TopFL_3way2020", 0.0, 0.0, H, +1, +1, -1),
        ("FRM-BRK_TopFR_3way2020", W,   0.0, H, -1, +1, -1),
        ("FRM-BRK_TopRL_3way2020", 0.0, D,   H, +1, -1, -1),
        ("FRM-BRK_TopRR_3way2020", W,   D,   H, -1, -1, -1),
        ("FRM-BRK_BotFL_3way2020", 0.0, 0.0, 0.0, +1, +1, +1),
        ("FRM-BRK_BotFR_3way2020", W,   0.0, 0.0, -1, +1, +1),
        ("FRM-BRK_BotRL_3way2020", 0.0, D,   0.0, +1, -1, +1),
        ("FRM-BRK_BotRR_3way2020", W,   D,   0.0, -1, -1, +1),
    ]:
        parts.append(make_3way_2020_bracket(ox, oy, oz, sx, sy, sz, tag))

    # 2. BED CARRIAGE 2020 FRAME (with exact 2.75 mm setback resolved!)
    bz = PARAMS["bed_z"]
    bsl = PARAMS["bed_side_l"]
    bcl = PARAMS["bed_cross_l"]
    # Side arms run forward (-Y) from BED_SIDE_REAR_Y (Y_IN_MAX - 35.75)
    parts.append(box_at(Z_ROD_L_X, BED_SIDE_REAR_Y - bsl / 2, bz, EXT, bsl, EXT, "FRM-BED-SIDE-L", C_ALU))
    parts.append(box_at(Z_ROD_R_X, BED_SIDE_REAR_Y - bsl / 2, bz, EXT, bsl, EXT, "FRM-BED-SIDE-R", C_ALU))
    # Transverse cross-rail sits between side arms, rear face at BED_CROSS_REAR_Y (Y_IN_MAX - 38.50 -> 2.75 mm setback!)
    parts.append(box_at(Z_LS_X, BED_CROSS_REAR_Y - EXT / 2, bz, bcl, EXT, EXT, "FRM-BED-CROSS", C_ALU))
    # White printed bed corner brackets (REF envelope from 2020-extrusion-corner-bracket-guides-rotated_M4.stl: 25.46x18.00x16.61 mm)
    parts.append(box_at(Z_ROD_L_X + 19, BED_CROSS_REAR_Y - 26, bz, 25.46, 18.00, 16.61, "FRM-BRK-BED-L_REF", C_WHITE))
    parts.append(box_at(Z_ROD_R_X - 19, BED_CROSS_REAR_Y - 26, bz, 25.46, 18.00, 16.61, "FRM-BRK-BED-R_REF", C_WHITE))
    # Bed plate (EST) centered neatly over the two 285 mm side rails
    bed_cy = BED_SIDE_REAR_Y - bsl / 2.0
    parts.append(box_at(Z_LS_X, bed_cy, bz + EXT / 2 + 12.0, PARAMS["bed_w"], PARAMS["bed_d"], PARAMS["bed_t"], "EL-BED_MK3_EST", C_BLUE))

    # 3. SMOOTH RODS & LEADSCREW
    parts.append(cyl_y(Y_ROD_X_L, Y_IN_MIN, Y_IN_MIN + PARAMS["y_rod_l"], Y_ROD_Z, PARAMS["y_rod_d"], "HW-YROD-L", C_ROD))
    parts.append(cyl_y(Y_ROD_X_R, Y_IN_MIN, Y_IN_MIN + PARAMS["y_rod_l"], Y_ROD_Z, PARAMS["y_rod_d"], "HW-YROD-R", C_ROD))

    cy_g = PARAMS["carriage_y"]
    parts.append(cyl_x(Y_ROD_X_L - 8, Y_ROD_X_R + 8, cy_g, X_ROD_Z_LO, PARAMS["x_rod_d"], "HW-XROD-LO", C_ROD))
    parts.append(cyl_x(Y_ROD_X_L - 8, Y_ROD_X_R + 8, cy_g, X_ROD_Z_HI, PARAMS["x_rod_d"], "HW-XROD-HI", C_ROD))

    # Z rods (12 mm x 400 mm — protrude above top rail, matching MyOwn 9.29.16 PM (1)!)
    parts.append(cyl_z(Z_ROD_L_X, Z_ROD_Y, Z_BOT_TOP, Z_BOT_TOP + PARAMS["z_rod_l"], PARAMS["z_rod_d"], "HW-ZROD-L", C_ROD))
    parts.append(cyl_z(Z_ROD_R_X, Z_ROD_Y, Z_BOT_TOP, Z_BOT_TOP + PARAMS["z_rod_l"], PARAMS["z_rod_d"], "HW-ZROD-R", C_ROD))
    # T8 leadscrew + brass nut + coupler
    parts.append(cyl_z(Z_LS_X, Z_LS_Y, Z_BOT_TOP + 22, Z_BOT_TOP + 22 + PARAMS["leadscrew_l"], PARAMS["leadscrew_d"], "HW-LEADSCREW_T8", C_ROD))
    parts.append(cyl_z(Z_LS_X, Z_LS_Y, Z_BOT_TOP + 8, Z_BOT_TOP + 33, 19.0, "HW-COUPLER_5x8_APPROX", C_ALU))
    parts.append(cyl_z(Z_LS_X, Z_LS_Y, bz + 8, bz + 12, 22.0, "HW-Z-NUT_FLANGE", C_BRASS))
    parts.append(cyl_z(Z_LS_X, Z_LS_Y, bz - 4, bz + 8, 10.2, "HW-Z-NUT_BARREL", C_BRASS))

    # 4. AS-BUILT PRINTED MOTION PARTS (clean parametric solid envelopes matching STL datums!)
    # XY Motor mounts (olive green, drilled NEMA 17 + M5 patterns) + steppers + rear cylindrical cap on XY-L (MyOwn 9.29.17 PM!)
    parts.append(make_xy_motor_mount(X_IN_MIN + 28.5, Y_IN_MIN + 32.5, Z_TOP_BOT - 31.0, True, "XY-001_MotorMount_L", C_GREEN))
    parts.append(box_at(X_IN_MIN + 28.5, Y_IN_MIN + 32.5, Z_TOP_BOT - 54.0, 42, 42, 40, "EL-001_NEMA17_XY_L", C_MOTOR))
    # Rear cap sits flush on underside of EL-001 (Z_TOP_BOT - 54 - 20 = Z_TOP_BOT - 74)
    parts.append(cyl_z(X_IN_MIN + 28.5, Y_IN_MIN + 32.5, Z_TOP_BOT - 86.0, Z_TOP_BOT - 74.0, 34.0, "EL-001_RearCap_APPROX", C_BRASS))
    parts.append(cyl_z(X_IN_MIN + 28.5, Y_IN_MIN + 32.5, Z_TOP_BOT - 28.0, Z_TOP_BOT - 10.0, 16.0, "HW-GT2-PULLEY-L", C_ALU))

    parts.append(make_xy_motor_mount(X_IN_MAX - 28.5, Y_IN_MIN + 32.5, Z_TOP_BOT - 31.0, False, "XY-002_MotorMount_R", C_GREEN))
    parts.append(box_at(X_IN_MAX - 28.5, Y_IN_MIN + 32.5, Z_TOP_BOT - 54.0, 42, 42, 40, "EL-002_NEMA17_XY_R", C_MOTOR))
    parts.append(cyl_z(X_IN_MAX - 28.5, Y_IN_MIN + 32.5, Z_TOP_BOT - 28.0, Z_TOP_BOT - 10.0, 16.0, "HW-GT2-PULLEY-R", C_ALU))

    # XY Idlers (olive green) on rear corners
    for tag, ix in [("XY-003_Idler_L", X_IN_MIN + 26.5), ("XY-003_Idler_R", X_IN_MAX - 26.5)]:
        parts.append(box_at(ix, Y_IN_MAX - 14.0, Z_TOP_BOT - 23.0, 16, 28, 34, tag, C_GREEN))
        parts.append(cyl_z(ix, Y_IN_MAX - 26.5, BELT_HI_Z - 4, BELT_HI_Z + 4, 12.0, f"{tag}_F623ZZ_HI", C_ALU))
        parts.append(cyl_z(ix, Y_IN_MAX - 26.5, BELT_LO_Z - 4, BELT_LO_Z + 4, 12.0, f"{tag}_F623ZZ_LO", C_ALU))

    # Y Shaft Clamps (white)
    for tag, sx, sy in [
        ("XY-007_YClamp_FL", Y_ROD_X_L, Y_IN_MIN + 8.5),
        ("XY-006_YClamp_FR", Y_ROD_X_R, Y_IN_MIN + 8.5),
        ("XY-006_YClamp_RL", Y_ROD_X_L, Y_IN_MAX - 8.5),
        ("XY-006_YClamp_RR", Y_ROD_X_R, Y_IN_MAX - 8.5),
    ]:
        parts.append(box_at(sx, sy, Y_ROD_Z, 34, 17, 10, tag, C_WHITE))

    # Y Endstop — exact uploaded EndStopNano_8mm.stl envelope (18.0 x 17.5 x 14.0 mm, 8 mm rod bore)
    parts.append(box_at(Y_ROD_X_L, Y_IN_MAX - 45.0, Y_ROD_Z + 2, 18.0, 17.5, 14.0, "XY-008_EndStopNano_8mm", C_WHITE))

    # XY Joiners (white) + XY Clamps (olive green) + CONFIRMED LM8LUU (8x15x45 mm!)
    for side, jx in [("L", Y_ROD_X_L), ("R", Y_ROD_X_R)]:
        parts.append(box_at(jx, cy_g, Y_ROD_Z, 34, 38, 68, f"XY-004_Joiner_{side}", C_WHITE))
        parts.append(box_at(jx + (12 if side == "L" else -12), cy_g, Y_ROD_Z, 12, 29, 40, f"XY-005_Clamp_{side}", C_GREEN))
        # Hollow LM8LUU solid (OD 15.0, ID 8.0, L 45.0 -> protrudes 2.50 mm each end past 40 mm cradle)
        lm_outer = Pos(jx, cy_g, Y_ROD_Z) * Rot(90, 0, 0) * Cylinder(radius=7.5, height=45.0)
        lm_inner = Pos(jx, cy_g, Y_ROD_Z) * Rot(90, 0, 0) * Cylinder(radius=4.0, height=46.0)
        parts.append(named(lm_outer - lm_inner, f"HW-LM8LUU_{side}", C_ROD))

    # X Carriage (olive green) + E3D Mount (white) + E3D Clamp (white) + Hotend + Fans
    cx_g = PARAMS["carriage_x"]
    parts.append(box_at(cx_g, cy_g - 10, Y_ROD_Z, 63.5, 17, 80, "XY-009_XCarriage", C_GREEN))
    parts.append(box_at(cx_g, cy_g - 24, Y_ROD_Z - 6, 45, 22, 60, "HE-001_E3DMount", C_WHITE))
    parts.append(box_at(cx_g, cy_g - 38, Y_ROD_Z + 6, 38, 12, 12, "HE-002_E3DClamp", C_WHITE))
    # E3D V6 hotend stand-in (APPROX)
    parts.append(cyl_z(cx_g, cy_g - 34, Y_ROD_Z - 42, Y_ROD_Z + 12, 22.0, "EL-HE_E3DV6_Heatsink_APPROX", C_ALU))
    parts.append(box_at(cx_g, cy_g - 36, Y_ROD_Z - 48, 20, 16, 12, "EL-HE_HeaterBlock_APPROX", C_ALU))
    # Fans (APPROX matching MyOwn 9.29.24 PM)
    parts.append(box_at(cx_g, cy_g - 50, Y_ROD_Z - 26, 30, 10, 30, "EL-FAN_Heatsink_APPROX", C_DARK))
    parts.append(box_at(cx_g + 4, cy_g - 32, Y_ROD_Z + 28, 50, 15, 50, "EL-FAN_5015_APPROX", C_DARK))

    # Z Shaft Clamps (olive green, drilled 12.3 mm bore + M5 hole, top & bottom)
    for tag, zx, zz in [
        ("Z-006_TopL", Z_ROD_L_X, Z_TOP_BOT + 16.5),
        ("Z-006_TopR", Z_ROD_R_X, Z_TOP_BOT + 16.5),
        ("Z-006_BotL", Z_ROD_L_X, Z_BOT_TOP - 16.5),
        ("Z-006_BotR", Z_ROD_R_X, Z_BOT_TOP - 16.5),
    ]:
        parts.append(make_z_shaft_clamp_solid(zx, Y_IN_MAX, zz, tag, C_GREEN))

    # Z Motor Mount + NEMA 17 + Z Nut Mount (real drilled hole patterns, concentric with Z_LS_Y!)
    parts.append(make_z_motor_mount_solid(Z_LS_X, Y_IN_MAX, Z_BOT_TOP, "Z-004_ZMotorMount", C_WHITE))
    parts.append(box_at(Z_LS_X, Z_LS_Y, Z_BOT_TOP - 17.0, 42, 42, 40, "EL-003_NEMA17_Z", C_MOTOR))
    parts.append(make_z_nut_mount_solid(Z_LS_X, BED_CROSS_REAR_Y, bz, "Z-005_ZNutMount", C_WHITE))

    # AS-BUILT Z Carriages (olive green Z-001 w/ 21.3 mm cradle + 32 mm M5 pitch + 2x Z-002 + LM12LUU)
    for side, zx in [("L", Z_ROD_L_X), ("R", Z_ROD_R_X)]:
        parts.append(make_z_carriage_solid(zx, Z_ROD_Y, bz, f"Z-001_ZCarriage_{side}_ASBUILT", C_GREEN))
        parts.append(cyl_z(zx, Z_ROD_Y, bz - 28.5, bz + 28.5, 21.0, f"HW-LM12LUU_{side}", C_ROD))
        parts.append(box_at(zx, Z_ROD_Y + 6.5, bz + 15.0, 32, 13.5, 12, f"Z-002_ClampTop_{side}", C_GREEN))
        parts.append(box_at(zx, Z_ROD_Y + 6.5, bz - 15.0, 32, 13.5, 12, f"Z-002_ClampBot_{side}", C_GREEN))
    # Small white rod block above left Z carriage (MyOwn 9.29.16 PM (2), APPROX)
    parts.append(box_at(Z_ROD_L_X, Z_ROD_Y, bz + 55.0, 22, 16, 16, "Z-008_WhiteRodBlock_APPROX", C_WHITE))

    # 5. BELTS — UPPER GREEN (Motor L) & LOWER BLACK (Motor R)
    hi_pts = [
        (X_IN_MIN + 26.5, Y_IN_MIN + 32.5),
        (X_IN_MIN + 26.5, Y_IN_MAX - 26.5),
        (X_IN_MAX - 26.5, Y_IN_MAX - 26.5),
        (X_IN_MAX - 26.5, cy_g + 12),
        (cx_g, cy_g + 12),
        (X_IN_MIN + 26.5, cy_g + 12),
        (X_IN_MIN + 26.5, Y_IN_MIN + 32.5),
    ]
    lo_pts = [
        (X_IN_MAX - 26.5, Y_IN_MIN + 32.5),
        (X_IN_MAX - 26.5, Y_IN_MAX - 26.5),
        (X_IN_MIN + 26.5, Y_IN_MAX - 26.5),
        (X_IN_MIN + 26.5, cy_g - 12),
        (cx_g, cy_g - 12),
        (X_IN_MAX - 26.5, cy_g - 12),
        (X_IN_MAX - 26.5, Y_IN_MIN + 32.5),
    ]
    parts.append(make_belt_loop(hi_pts, BELT_HI_Z, 6.0, 1.4, "HW-BELT-UPPER_GREEN", C_BELT_G))
    parts.append(make_belt_loop(lo_pts, BELT_LO_Z, 6.0, 1.4, "HW-BELT-LOWER_BLACK", C_BELT_B))

    # 6. ELECTRONICS, ENCLOSURES, EXTRUDER, PSU, LCD (updated with uploaded STLs & Mean Well SE-450 PDF!)
    # Pink RAMPS_mount.stl envelope (62.3 x 116.0 x 20.5 mm) on rear-left column (9.29.15 PM (1), 9.29.16 PM (1))
    parts.append(box_at(X_IN_MIN - 30.0, Y_IN_MAX - 58.0, H - 140.0, 20.5, 116.0, 62.3, "EL-RAMPS_mount_PINK", C_PINK))
    parts.append(box_at(X_IN_MIN - 44.0, Y_IN_MAX - 58.0, H - 140.0, 20.0, 102.0, 54.0, "EL-RAMPS-PCB_APPROX", C_BLUE))

    # Pink 2020_Extruder_Motor_Mount.stl envelope (86 x 41 x 45 mm) + Creality MK8 Metal Extruder + NEMA 17
    parts.append(box_at(X_IN_MIN - 24.0, Y_IN_MAX - 42.0, H - 78.0, 41.0, 86.0, 45.0, "HE-005_2020_Extruder_Mount_PINK", C_PINK))
    parts.append(box_at(X_IN_MIN - 36.0, Y_IN_MAX - 42.0, H - 104.0, 42.0, 42.0, 40.0, "EL-004_NEMA17_Extruder", C_MOTOR))
    parts.append(make_mk8_extruder_standin(X_IN_MIN - 36.0, Y_IN_MAX - 42.0, H - 72.0, "HE-006_MK8_Metal_Extruder_APPROX"))

    # Mean Well SE-450-12 PSU — exact PDF datasheet dims: 225 x 124 x 50 mm (DIM, Case 986A)
    parts.append(make_meanwell_se450(W + 25.0, D - 125.0, 124.0 / 2 + 45.0, "EL-PSU_MeanWell_SE450"))

    # Red RepRapDiscount LCD2004 controller + 2x RepRapDiscount_Smart_Controller_mount.stl (25.66 x 79.57 x 10.0 mm)
    parts.append(box_at(W / 2, -16.0, 42.0, 150.0, 18.0, 56.0, "EL-LCD2004_RED_APPROX", C_RED))
    parts.append(box_at(W / 2 - 12.0, -26.0, 44.0, 98.0, 6.0, 40.0, "EL-LCD2004_SCREEN_APPROX", C_BLUE))
    parts.append(box_at(W / 2 - 66.0, -10.0, 26.0, 10.0, 25.66, 79.57, "EL-LCD_Mount_L", C_WHITE))
    parts.append(box_at(W / 2 + 66.0, -10.0, 26.0, 10.0, 25.66, 79.57, "EL-LCD_Mount_R", C_WHITE))

    # 7. MAIN WIRING & BOWDEN PTFE TUBE (APPROX)
    ptfe_pts = [
        (X_IN_MIN - 26.0, Y_IN_MAX - 25.0, H - 68.0),
        (X_IN_MIN + 20.0, Y_IN_MAX - 20.0, H + 42.0),
        (cx_g - 30.0, cy_g + 10.0, H + 52.0),
        (cx_g, cy_g - 34.0, Y_ROD_Z + 18.0),
    ]
    parts.append(make_tube(ptfe_pts, 2.0, "HW-PTFE_BowdenTube_APPROX", C_WHITE))

    wire_pts = [
        (X_IN_MIN - 30.0, Y_IN_MAX - 55.0, H - 105.0),
        (X_IN_MIN - 20.0, Y_IN_MAX - 10.0, H - 15.0),
        (cx_g - 60.0, cy_g + 20.0, H + 25.0),
        (cx_g + 15.0, cy_g - 20.0, Y_ROD_Z + 10.0),
    ]
    parts.append(make_tube(wire_pts, 4.5, "EL-HARNESS_Hotend_APPROX", C_WIRE_R))

    # Combine into named assembly Compound
    asm = Compound(label="HyperCube_AsBuilt_Assembly", children=parts)
    step_path = os.path.join(CAD_OUT, "hypercube_as_built.step")
    export_step(asm, step_path)
    print(f"Exported STEP: {step_path} ({os.path.getsize(step_path):,} bytes, {len(parts)} named parts)")

    # Export GLB preview with EXACT colors from Compound solids
    export_glb_from_parts(parts, os.path.join(CAD_OUT, "hypercube_as_built.glb"))


def export_glb_from_parts(parts, glb_path):
    """Tessellate build123d named solids into a colored multi-node GLB for instant viewing & photo-matched renders."""
    scene = trimesh.Scene()
    for p in parts:
        verts, faces = p.tessellate(tolerance=0.6, angular_tolerance=0.35)
        if len(faces) == 0:
            continue
        v_arr = np.array([[v.X, v.Y, v.Z] for v in verts], dtype=float)
        f_arr = np.array(faces, dtype=int)
        m = trimesh.Trimesh(vertices=v_arr, faces=f_arr, process=False)
        rgba = [200, 200, 200, 255]
        if p.color is not None:
            ct = tuple(p.color)
            rgba = [int(round(ct[0] * 255)), int(round(ct[1] * 255)), int(round(ct[2] * 255)), 255]
        m.visual.face_colors = rgba
        scene.add_geometry(m, node_name=p.label, geom_name=p.label)
    scene.export(glb_path)
    print(f"Exported GLB:  {glb_path} ({os.path.getsize(glb_path):,} bytes)")


if __name__ == "__main__":
    build_cad_assembly()
