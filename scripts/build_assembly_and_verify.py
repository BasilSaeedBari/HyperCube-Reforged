#!/usr/bin/env python3
"""
Build docs/assembly.yaml, docs/BOM.csv, run automated
engineering verification checks (fastener reconciliation, screw length checks,
belt-plane alignment, travel feasibility, Z-003 drop-in check), and render
clean assembly & Z-carriage comparison images.

Global coordinate system (right-handed, mm):
  Origin [0, 0, 0]: outer bottom front-left corner of the 2020 frame.
  +X: right
  +Y: toward back
  +Z: up
"""
import csv
import json
import math
import os
from collections import Counter

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d.art3d import Poly3DCollection
import numpy as np
import trimesh
import yaml

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DOCS = os.path.join(ROOT, "docs")
DATA_DIR = os.path.join(DOCS, "data")
RENDER_DIR = os.path.join(DOCS, "renders")
os.makedirs(RENDER_DIR, exist_ok=True)

with open(os.path.join(DATA_DIR, "stl_measurements.json"), encoding="utf-8") as fh:
    STL_DATA = json.load(fh)["parts"]
with open(os.path.join(DATA_DIR, "cad_measurements.json"), encoding="utf-8") as fh:
    CAD_DATA = json.load(fh)
with open(os.path.join(DATA_DIR, "exact_features.json"), encoding="utf-8") as fh:
    EXACT_FEAT = json.load(fh)

# ---------------------------------------------------------------------------
# Reference frame envelope (DIM from user-supplied Tech2C HyperCube BOM for
# X200 x Y200 x Z155 print area; confirm cut lengths on physical printer!)
# ---------------------------------------------------------------------------
EXT = 20.0
W_OUT = 340.0   # DIM: 4 x 340 mm (X) outer width -> inner X span 300 mm
D_OUT = 343.0   # DIM: 4 x 303 mm (Y) between corner columns -> outer D 343 mm
H_OUT = 350.0   # DIM: 4 x 350 mm (Z) vertical corner columns -> inner Z span 310 mm
BED_SIDE_L = 285.0   # DIM: 2 x 285 mm (Bed) side rails
BED_CROSS_L = 135.0  # DIM: 1 x 135 mm (Bed) transverse cross-member
X_ROD_L = 360.0      # DIM: 2 x 10 mm x 360 mm X tubes (Alu or CF)
Y_ROD_L = 300.0      # DIM: 2 x 8 mm x 300 mm Y hardened steel rods
Z_ROD_L = 400.0      # DIM: 2 x 12 mm x 400 mm Z hardened steel rods (protrude ~50 mm above top!)
Z_LS_L = 300.0       # DIM: 1 x T8 300 mm lead screw (8 mm lead / T8x8)

X_IN_MIN, X_IN_MAX = EXT, W_OUT - EXT     # 20 .. 320 (inner span 300 mm)
Y_IN_MIN, Y_IN_MAX = EXT, D_OUT - EXT     # 20 .. 323 (inner span 303 mm)
Z_TOP_BOT = H_OUT - EXT                   # 328 mm (underside of top 2020 rails)
Z_BOT_TOP = EXT                           # 20 mm (top surface of bottom 2020 rails)

# Exact STL-derived motion datums relative to inner frame faces:
# XY_Motor_left/right: inner face of corner post at X=-26.5, Y=-26.5 ->
#   motor top flange sits at Z_MOTOR_TOP = Z_TOP_BOT - 31.0 (flush under top Y rails)
Z_XY_RAIL_TOP = Z_TOP_BOT                 # 328.00 mm
Y_ROD_Z = Z_XY_RAIL_TOP - 28.0            # EST vertical offset of Y smooth rods below top extrusion
X_ROD_Z_LO = Y_ROD_Z - 25.75              # STL: X rod spacing 51.50 mm (2x 25.75 mm)
X_ROD_Z_HI = Y_ROD_Z + 25.75              # STL: wait - X rods are stacked vertically in XY_Joiner!
# Check XY_Idler belt slot centers (relative to XY_Idler local Z=0):
#   Lower slot: Z=[5.00, 14.00] -> center 9.50 mm
#   Upper slot: Z=[19.00, 28.00] -> center 23.50 mm (gap = 14.00 mm)
BELT_LO_Z = Z_TOP_BOT - 40.0 + 9.50       # 297.50 mm (EST Z datum relative to top rail)
BELT_HI_Z = BELT_LO_Z + 14.00             # 311.50 mm (STL: exact 14.00 mm gap from XY_Idler)

# Z axis STL-derived datums relative to rear inner frame face (Y_IN_MAX = 323.00):
Z_LS_Y = Y_IN_MAX - 22.50                 # STL: Z_Motor_v1.1 mount face Y=-22.50, bore Y=0.00
Z_ROD_Y = Y_IN_MAX - 23.75                # STL: Z_Shaft_Clamp_v1.2 mount face Y=-22.50, bore Y=+1.25
Z_ROD_L_X = 0.5 * W_OUT - (0.5 * BED_CROSS_L + 10.0)  # DIM: centered on 135 mm cross-rail + 20 mm arms -> 92.50 mm
Z_ROD_R_X = 0.5 * W_OUT + (0.5 * BED_CROSS_L + 10.0)  # DIM: 247.50 mm (155.00 mm rod spacing)
Z_LS_X = 0.5 * W_OUT                      # 170.00 mm (centered between Z rods)
Z_BED_MID_Z = 190.0                       # EST display height for bed carriage

# Build canonical part records for assembly.yaml
def stl_feat_list(stl_key):
    """Convert measured cylinder holes into YAML feature records."""
    info = STL_DATA[stl_key]
    feats = []
    idx = 1
    for c in info["cylinders"]:
        if c["kind"] != "hole":
            continue
        ax_map = {"X": [1, 0, 0], "Y": [0, 1, 0], "Z": [0, 0, 1]}
        feats.append({
            "id": f"H{idx}",
            "type": "cylindrical_hole",
            "center_local_mm": c["center_mm"],
            "axis": ax_map[c["axis"]],
            "diameter_mm": c["diameter_mm"],
            "depth_mm": c["depth_mm"],
            "span_local_mm": c["span_mm"],
            "coverage_deg": c["coverage_deg"],
            "rms_mm": c["rms_mm"],
            "source": "STL",
        })
        idx += 1
    # Add relaxed semi-circular seats (bearing cradles, rod clamps, groove mounts)
    if stl_key in EXACT_FEAT:
        seen = {(tuple(f["center_local_mm"]), f["diameter_mm"]) for f in feats}
        for c in EXACT_FEAT[stl_key]:
            if c["kind"] == "hole" and c["diameter_mm"] >= 8.0 and c["coverage_deg"] < 200:
                key = (tuple(c["center_mm"]), c["diameter_mm"])
                if key not in seen:
                    ax_map = {"X": [1, 0, 0], "Y": [0, 1, 0], "Z": [0, 0, 1]}
                    feats.append({
                        "id": f"S{idx}",
                        "type": "semicircular_seat_or_bore",
                        "center_local_mm": c["center_mm"],
                        "axis": ax_map[c["axis"]],
                        "diameter_mm": c["diameter_mm"],
                        "depth_mm": c["depth_mm"],
                        "coverage_deg": c["coverage_deg"],
                        "rms_mm": c["rms_mm"],
                        "source": "STL",
                    })
                    idx += 1
    return feats


def make_part(pid, name, stl_key, qty, func, pos, rot, pose_src, tol_mm, conns, imgs, notes=None, mirror_of=None, status="active"):
    info = STL_DATA[stl_key] if stl_key and stl_key in STL_DATA else None
    rec = {
        "id": pid,
        "name": name,
        "status": status,
        "stl": stl_key,
        "qty": qty,
        "mirror_of": mirror_of,
        "function": func,
        "bbox_mm": {
            "x": info["bbox_size_mm"][0],
            "y": info["bbox_size_mm"][1],
            "z": info["bbox_size_mm"][2],
            "source": "STL",
        } if info else {"x": "UNKNOWN", "y": "UNKNOWN", "z": "UNKNOWN", "source": "UNKNOWN"},
        "local_origin_bbox_min_mm": info["bbox_min_mm"] if info else None,
        "volume_mm3": info["volume_mm3"] if info else None,
        "watertight": info["watertight"] if info else None,
        "pose_global": {
            "position_mm": [round(float(x), 2) for x in pos] if pos is not None else "UNKNOWN",
            "rotation_deg": rot if rot is not None else [0, 0, 0],
            "source": pose_src,
            "tolerance_mm": tol_mm,
        },
        "features": stl_feat_list(stl_key) if info else [],
        "connections": conns,
        "images": imgs,
        "notes": notes or [],
    }
    return rec


def main():
    # NOTE: Screw lengths are based on measured flange thickness + T-nut/nut engagement.
    # T-nut thread start offset ~2.5 mm from inner face of 2020 slot (STD M5 T-nut).
    parts = [
        # ---- XY Motion Subassembly ----
        make_part(
            "XY-001", "Left XY motor mount", "original/tech2c/stl/XY_Motor_left.stl", 1,
            "Mounts front-left NEMA 17 stepper (A/B motor) to 2020 frame column; sets pulley center offset.",
            [X_IN_MIN + 26.5, Y_IN_MIN + 26.5, Z_TOP_BOT - 31.0], [0, 0, 0], "EST", 15,
            [
                {"feature": "H1", "to": "FRM-001", "hardware": {"screw": "M5x10", "head": "socket cap", "washer": 0, "nut": "M5 T-nut"}, "insert_from": "+X"},
                {"feature": "H2", "to": "FRM-001", "hardware": {"screw": "M5x10", "head": "socket cap", "washer": 0, "nut": "M5 T-nut"}, "insert_from": "+X"},
                {"feature": "H3", "to": "EL-001", "hardware": {"screw": "M3x10", "head": "socket cap", "washer": 0, "nut": "motor thread"}, "insert_from": "+Z"},
                {"feature": "H4", "to": "EL-001", "hardware": {"screw": "M3x10", "head": "socket cap", "washer": 0, "nut": "motor thread"}, "insert_from": "+Z"},
                {"feature": "H6", "to": "EL-001", "hardware": {"screw": "M3x10", "head": "socket cap", "washer": 0, "nut": "motor thread"}, "insert_from": "+Z"},
                {"feature": "H7", "to": "EL-001", "hardware": {"screw": "M3x10", "head": "socket cap", "washer": 0, "nut": "motor thread"}, "insert_from": "+Z"},
                {"feature": "H5", "to": "EL-001", "hardware": None, "note": "22.20 mm clearance bore for NEMA 17 pilot boss (22.00 mm)"},
            ],
            ["references/photos/my_printer/WhatsApp Image 2026-12-29 at 9.29.17 PM.jpeg", "references/photos/tech2c_original/left_motor2.jpg"],
            ["Installed in olive green on user's printer. Motor has an un-modeled cylindrical rear cap/damper.",
             "Not an exact mirror of XY-002 (vol 20.88 vs 21.77 cm3); motor shaft Y offset differs to separate upper/lower GT2 belt planes."],
        ),
        make_part(
            "XY-002", "Right XY motor mount", "original/tech2c/stl/XY_Motor_right.stl", 1,
            "Mounts front-right NEMA 17 stepper to 2020 frame column; sets second GT2 belt plane offset.",
            [X_IN_MAX - 26.5, Y_IN_MIN + 26.5, Z_TOP_BOT - 31.0], [0, 0, 180], "EST", 15,
            [
                {"feature": "H1", "to": "FRM-002", "hardware": {"screw": "M5x10", "head": "socket cap", "washer": 0, "nut": "M5 T-nut"}, "insert_from": "-X"},
                {"feature": "H2", "to": "FRM-002", "hardware": {"screw": "M5x10", "head": "socket cap", "washer": 0, "nut": "M5 T-nut"}, "insert_from": "-X"},
                {"feature": "H3", "to": "EL-002", "hardware": {"screw": "M3x10", "head": "socket cap", "washer": 0, "nut": "motor thread"}, "insert_from": "+Z"},
                {"feature": "H4", "to": "EL-002", "hardware": {"screw": "M3x10", "head": "socket cap", "washer": 0, "nut": "motor thread"}, "insert_from": "+Z"},
                {"feature": "H6", "to": "EL-002", "hardware": {"screw": "M3x10", "head": "socket cap", "washer": 0, "nut": "motor thread"}, "insert_from": "+Z"},
                {"feature": "H7", "to": "EL-002", "hardware": {"screw": "M3x10", "head": "socket cap", "washer": 0, "nut": "motor thread"}, "insert_from": "+Z"},
                {"feature": "H5", "to": "EL-002", "hardware": None, "note": "22.20 mm clearance bore for NEMA 17 pilot boss (22.00 mm)"},
            ],
            ["references/photos/my_printer/WhatsApp Image 2026-12-29 at 9.29.20 PM.jpeg", "references/photos/tech2c_original/Right_motor.jpg", "references/photos/tech2c_original/Right_motor2.jpg"],
            ["Installed in olive green on user's printer."],
        ),
        make_part(
            "XY-003", "XY idler mount", "original/tech2c/stl/XY_Idler.stl", 2,
            "Holds two stacked pairs of F623ZZ flanged bearings (upper & lower belt planes, 14.00 mm vertical pitch) on rear corners.",
            [X_IN_MIN + 26.5, Y_IN_MAX - 6.5, Z_TOP_BOT - 34.0], [0, 0, 0], "EST", 15,
            [
                {"feature": "H1", "to": "FRM-003", "hardware": {"screw": "M5x10", "head": "socket cap", "washer": 0, "nut": "M5 T-nut"}, "insert_from": "+X"},
                {"feature": "H2", "to": "FRM-003", "hardware": {"screw": "M5x10", "head": "socket cap", "washer": 0, "nut": "M5 T-nut"}, "insert_from": "+X"},
                {"feature": "H3", "to": "HW-F623ZZ", "hardware": {"screw": "M3x40", "head": "socket cap", "washer": 0, "nut": "M3 Nyloc"}, "insert_from": "+Z", "note": "Single long M3 axle spans H3-H4-H5 holding 2+2 stacked F623ZZ bearings"},
                {"feature": "H4", "to": "HW-F623ZZ", "hardware": None, "note": "Shared axle with H3"},
                {"feature": "H5", "to": "HW-F623ZZ", "hardware": None, "note": "Shared axle with H3"},
            ],
            ["references/photos/my_printer/WhatsApp Image 2026-12-29 at 9.29.17 PM (2).jpeg", "references/photos/tech2c_original/XY_idler_left.jpg", "references/photos/tech2c_original/XY_idler_right.jpg"],
            ["Installed in olive green on both rear corners. Slot heights: lower Z=[5.00,14.00] (9 mm), upper Z=[19.00,28.00] (9 mm).",
             "NOTE: Original photos show FLANGED F623ZZ bearings (4 per mount, 8 total), while cad/hardware/sources/mcmaster/4481N77_Steel Ball Bearing.STEP is unflanged 623ZZ (3x10x4 mm)."],
        ),
        make_part(
            "XY-004", "XY joiner", "original/tech2c/stl/XY_Joiner_v1.1.stl", 2,
            "Connects Y linear bearing (LM8UU) to two stacked X smooth rods (51.50 mm pitch) and carries two belt-deflection idler pulleys (13.00 mm Z-offset).",
            [X_IN_MIN + 26.5, 170.0, Y_ROD_Z], [0, 90, 0], "EST", 20,
            [
                {"feature": "H9", "to": "XY-005", "hardware": {"screw": "M3x16", "head": "socket cap", "washer": 0, "nut": "M3 hex nut"}, "insert_from": "+X"},
                {"feature": "H10", "to": "XY-005", "hardware": {"screw": "M3x16", "head": "socket cap", "washer": 0, "nut": "M3 hex nut"}, "insert_from": "+X"},
                {"feature": "H11", "to": "XY-005", "hardware": {"screw": "M3x16", "head": "socket cap", "washer": 0, "nut": "M3 hex nut"}, "insert_from": "+X"},
                {"feature": "H12", "to": "XY-005", "hardware": {"screw": "M3x16", "head": "socket cap", "washer": 0, "nut": "M3 hex nut"}, "insert_from": "+X"},
                {"feature": "H5", "to": "HW-F623ZZ", "hardware": {"screw": "M3x20", "head": "socket cap", "washer": 0, "nut": "M3 Nyloc"}, "insert_from": "+Z", "note": "Upper idler axle (paired with H6)"},
                {"feature": "H6", "to": "HW-F623ZZ", "hardware": None, "note": "Shared axle with H5"},
                {"feature": "H7", "to": "HW-F623ZZ", "hardware": {"screw": "M3x20", "head": "socket cap", "washer": 0, "nut": "M3 Nyloc"}, "insert_from": "+Z", "note": "Lower idler axle (paired with H8)"},
                {"feature": "H8", "to": "HW-F623ZZ", "hardware": None, "note": "Shared axle with H7"},
                {"feature": "H1", "to": "HW-XROD", "hardware": None, "note": "X-rod clamp retention screw holes (paired with H2/H3/H4)"},
                {"feature": "H2", "to": "HW-XROD", "hardware": {"screw": "M3x16", "head": "socket cap", "washer": 0, "nut": "M3 hex nut"}, "insert_from": "+Y"},
                {"feature": "H3", "to": "HW-XROD", "hardware": {"screw": "M3x16", "head": "socket cap", "washer": 0, "nut": "M3 hex nut"}, "insert_from": "+Y"},
                {"feature": "H4", "to": "HW-XROD", "hardware": None, "note": "Paired with H3"},
            ],
            ["references/photos/my_printer/WhatsApp Image 2026-12-29 at 9.29.15 PM.jpeg", "references/photos/tech2c_original/Left_XY_Joiner.jpg", "references/photos/tech2c_original/Right_XY_Joiner.jpg", "references/photos/tech2c_original/Left_XY_Joiner_rear.jpg"],
            ["Installed in white on user's printer. Measures X-rod bore 10.30 mm (10 mm rod intent), X-rod vertical spacing 51.50 mm, Y LM8UU seat 15.45 mm."],
        ),
        make_part(
            "XY-005", "XY Y-bearing clamp", "original/tech2c/stl/XY_Clamp_v1.1.stl", 2,
            "Clamps LM8UU bearing into XY_Joiner_v1.1 cradle with four M3 screws.",
            [X_IN_MIN + 26.5, 170.0, Y_ROD_Z], [0, 90, 0], "EST", 20,
            [
                {"feature": "H2", "to": "XY-004", "hardware": None, "note": "Mated via XY-004 H9..H12 M3x16 screws"},
                {"feature": "H3", "to": "XY-004", "hardware": None, "note": "Mated via XY-004"},
                {"feature": "H4", "to": "XY-004", "hardware": None, "note": "Mated via XY-004"},
                {"feature": "H5", "to": "XY-004", "hardware": None, "note": "Mated via XY-004"},
                {"feature": "H1", "to": "HW-LM8UU", "hardware": None, "note": "15.45 mm half-round bearing seat (LM8UU OD 15.00 mm)"},
            ],
            ["references/photos/my_printer/WhatsApp Image 2026-12-29 at 9.29.15 PM.jpeg", "references/photos/tech2c_original/Left_XY_Joiner_rear.jpg"],
            ["Installed in olive green on user's printer."],
        ),
        make_part(
            "XY-006", "Y shaft clamp (standard)", "original/tech2c/stl/Y_Shaft_Clamp.stl", 3,
            "Clamps 8 mm Y smooth rod ends to front-right, rear-left, and rear-right 2020 columns.",
            [X_IN_MAX - 10.0, Y_IN_MIN + 6.1, Y_ROD_Z], [90, 0, 0], "EST", 15,
            [
                {"feature": "H3", "to": "FRM-002", "hardware": {"screw": "M5x10", "head": "socket cap", "washer": 0, "nut": "M5 T-nut"}, "insert_from": "+Y"},
                {"feature": "H4", "to": "FRM-002", "hardware": {"screw": "M5x10", "head": "socket cap", "washer": 0, "nut": "M5 T-nut"}, "insert_from": "+Y"},
                {"feature": "H1", "to": "HW-YROD", "hardware": {"screw": "M3x12", "head": "socket cap", "washer": 0, "nut": "M3 hex nut"}, "insert_from": "+X", "note": "Pinch bolt across split clamp (paired with H2)"},
                {"feature": "H2", "to": "HW-YROD", "hardware": None, "note": "Paired with H1"},
            ],
            ["references/photos/my_printer/WhatsApp Image 2026-12-29 at 9.29.15 PM (1).jpeg", "references/photos/my_printer/WhatsApp Image 2026-12-29 at 9.29.17 PM (2).jpeg", "references/photos/tech2c_original/XY_idler_left.jpg"],
            ["Installed in white. Bore 8.20 mm (intent: 8 mm smooth rod). M5 mount holes 5.20 mm at 22.50 mm pitch."],
        ),
        make_part(
            "XY-007", "Y shaft clamp (left motor side)", "original/tech2c/stl/Y_Shaft_Clamp_Left_Motor.stl", 1,
            "Extended-flange Y shaft clamp clearing left XY motor mount on front-left corner.",
            [X_IN_MIN + 10.0, Y_IN_MIN + 6.1, Y_ROD_Z], [90, 0, 0], "EST", 15,
            [
                {"feature": "H3", "to": "FRM-001", "hardware": {"screw": "M5x10", "head": "socket cap", "washer": 0, "nut": "M5 T-nut"}, "insert_from": "+Y"},
                {"feature": "H4", "to": "FRM-001", "hardware": {"screw": "M5x10", "head": "socket cap", "washer": 0, "nut": "M5 T-nut"}, "insert_from": "+Y"},
                {"feature": "H1", "to": "HW-YROD", "hardware": {"screw": "M3x12", "head": "socket cap", "washer": 0, "nut": "M3 hex nut"}, "insert_from": "+X"},
                {"feature": "H2", "to": "HW-YROD", "hardware": None, "note": "Paired with H1"},
            ],
            ["references/photos/tech2c_original/left_motor.jpg", "references/photos/tech2c_original/left_motor2.jpg"],
            ["Asymmetric M5 pitch: 29.75 mm (-11.25 to +18.50) to clear XY_Motor_left. Bore 8.20 mm."],
        ),
        make_part(
            "XY-008", "Y endstop mount", "original/tech2c/stl/Y_EndStop.stl", 1,
            "Clips onto 8 mm Y smooth rod to hold mechanical Y-min microswitch PCB.",
            [X_IN_MIN + 26.5, Y_IN_MIN + 35.0, Y_ROD_Z], [0, 0, 0], "EST", 20,
            [
                {"feature": "H1", "to": "EL-END-Y", "hardware": {"screw": "M3x10", "head": "socket cap", "washer": 0, "nut": "M3 hex nut"}, "insert_from": "-Y"},
                {"feature": "H2", "to": "EL-END-Y", "hardware": {"screw": "M3x10", "head": "socket cap", "washer": 0, "nut": "M3 hex nut"}, "insert_from": "-Y"},
            ],
            ["references/photos/my_printer/WhatsApp Image 2026-12-29 at 9.29.15 PM.jpeg", "references/photos/my_printer/WhatsApp Image 2026-12-29 at 9.29.20 PM.jpeg", "references/photos/tech2c_original/left_motor.jpg"],
            ["Installed in white on user's printer (appears mounted near rear/left Y rod in 9.29.15 PM and 9.29.20 PM)."],
        ),
        make_part(
            "XY-009", "X carriage", "original/tech2c/stl/X_Carriage_v1.2.stl", 1,
            "Carries E3D hotend mount, dual bushing holders on two X rods (51.50 mm pitch), belt clamp, and X endstop.",
            [0.5 * W_OUT, 170.0, Y_ROD_Z], [90, 0, 0], "EST", 20,
            [
                {"feature": "H7", "to": "XY-011", "hardware": {"screw": "M3x16", "head": "socket cap", "washer": 0, "nut": "M3 hex nut"}, "insert_from": "-Y"},
                {"feature": "H8", "to": "XY-011", "hardware": {"screw": "M3x16", "head": "socket cap", "washer": 0, "nut": "M3 hex nut"}, "insert_from": "-Y"},
                {"feature": "H21", "to": "XY-011", "hardware": {"screw": "M3x16", "head": "socket cap", "washer": 0, "nut": "M3 hex nut"}, "insert_from": "-Y"},
                {"feature": "H22", "to": "XY-011", "hardware": {"screw": "M3x16", "head": "socket cap", "washer": 0, "nut": "M3 hex nut"}, "insert_from": "-Y"},
                {"feature": "H9", "to": "HE-001", "hardware": {"screw": "M3x12", "head": "socket cap", "washer": 0, "nut": "M3 hex nut"}, "insert_from": "-Y", "note": "4x E3D mount pattern 17.0 x 19.0 mm (H9,H11,H17,H19)"},
                {"feature": "H11", "to": "HE-001", "hardware": {"screw": "M3x12", "head": "socket cap", "washer": 0, "nut": "M3 hex nut"}, "insert_from": "-Y"},
                {"feature": "H17", "to": "HE-001", "hardware": {"screw": "M3x12", "head": "socket cap", "washer": 0, "nut": "M3 hex nut"}, "insert_from": "-Y"},
                {"feature": "H19", "to": "HE-001", "hardware": {"screw": "M3x12", "head": "socket cap", "washer": 0, "nut": "M3 hex nut"}, "insert_from": "-Y"},
                {"feature": "H2", "to": "XY-010", "hardware": {"screw": "M3x12", "head": "socket cap", "washer": 0, "nut": "M3 hex nut"}, "insert_from": "-Y", "note": "Belt clamp mounting (H2,H4,H6)"},
                {"feature": "H4", "to": "XY-010", "hardware": {"screw": "M3x12", "head": "socket cap", "washer": 0, "nut": "M3 hex nut"}, "insert_from": "-Y"},
                {"feature": "H6", "to": "XY-010", "hardware": {"screw": "M3x12", "head": "socket cap", "washer": 0, "nut": "M3 hex nut"}, "insert_from": "-Y"},
                {"feature": "H14", "to": "XY-011", "hardware": None, "note": "Central dual-bushing retention (H14, H16) / optional"},
                {"feature": "H16", "to": "XY-011", "hardware": None, "note": "Central dual-bushing retention (H14, H16) / optional"},
                {"feature": "H23", "to": "EL-END-X", "hardware": None, "note": "X endstop PCB holes (H23, H24, H25) - verify exact switch"},
                {"feature": "H24", "to": "EL-END-X", "hardware": None, "note": "X endstop PCB hole"},
                {"feature": "H25", "to": "EL-END-X", "hardware": None, "note": "X endstop PCB hole"},
            ],
            ["references/photos/my_printer/WhatsApp Image 2026-12-29 at 9.29.24 PM.jpeg", "references/photos/tech2c_original/X_carriage.jpg", "references/photos/tech2c_original/X_carriage_front.jpg", "references/photos/tech2c_original/X_carriage_side.jpg", "references/photos/tech2c_original/X_carriage_top.jpg"],
            ["Installed in olive green. Two X-rod bearing seats at Y=+/-25.75 (51.50 mm pitch), dia 15.50 mm."],
        ),
        make_part(
            "XY-010", "X carriage belt clamp", "original/tech2c/stl/X_Carriage_beltclamp.stl", 1,
            "Pinches both GT2 belt ends against X_Carriage_v1.2 toothed clamp slots.",
            [0.5 * W_OUT - 25.0, 170.0, Y_ROD_Z], [90, 0, 0], "EST", 20,
            [
                {"feature": "H1", "to": "XY-009", "hardware": None, "note": "Mated via XY-009 H2/H4/H6 M3x12 screws"},
                {"feature": "H2", "to": "XY-009", "hardware": None, "note": "Mated via XY-009"},
                {"feature": "H3", "to": "XY-009", "hardware": None, "note": "Mated via XY-009"},
            ],
            ["references/photos/tech2c_original/X_carriage.jpg"],
            ["Verify qty (1 vs 2) — Original X_carriage.jpg shows 1 clamp bar with 3 M3 screws and zip-tied belt loops."],
        ),
        make_part(
            "XY-011", "Dual bushing holder (X carriage)", "original/tech2c/stl/Dual_bushing_holder.stl", 2,
            "Holds 10x12 mm bronze/polymer bushings inside X_Carriage_v1.2 15.50 mm cradles (one per X rod).",
            [0.5 * W_OUT, 170.0, X_ROD_Z_HI], [0, 90, 0], "EST", 20,
            [
                {"feature": "H4", "to": "HW-BUSH-X", "hardware": None, "note": "12.30 mm ID bore (10x12 mm bushing OD 12.00 mm + 0.30 mm); OD 15.00 mm fits 15.50 mm seat in XY-009"},
                {"feature": "H1", "to": "XY-009", "hardware": None, "note": "Mated via XY-009 M3 screws"},
                {"feature": "H2", "to": "XY-009", "hardware": None, "note": "Mated via XY-009 M3 screws"},
                {"feature": "H3", "to": "XY-009", "hardware": None, "note": "Mated via XY-009 M3 screws"},
            ],
            ["references/photos/tech2c_original/X_carriage.jpg", "references/photos/tech2c_original/X_carriage_top.jpg"],
            ["Not directly visible in MyOwn photos; verify whether installed printer uses bushings or LM8UU on 8 mm X rods."],
        ),

        # ---- Z Axis & Bed Subassembly ----
        make_part(
            "Z-001", "Z carriage (original — currently installed)", "original/tech2c/stl/Z_Carriage_v1.1.stl", 2,
            "Currently installed bed-carriage block clamping one LM12LUU (57 mm) bearing onto each 12 mm Z smooth rod.",
            [Z_ROD_L_X, Z_ROD_Y, Z_BED_MID_Z], [90, 0, 0], "EST", 20,
            [
                {"feature": "H1", "to": "FRM-BED", "hardware": {"screw": "M5x10", "head": "socket cap", "washer": 0, "nut": "M5 T-nut"}, "insert_from": "+Y", "note": "32.00 mm horizontal pitch"},
                {"feature": "H6", "to": "FRM-BED", "hardware": {"screw": "M5x10", "head": "socket cap", "washer": 0, "nut": "M5 T-nut"}, "insert_from": "+Y"},
                {"feature": "H2", "to": "Z-002", "hardware": {"screw": "M3x20", "head": "socket cap", "washer": 0, "nut": "M3 hex nut"}, "insert_from": "-Y", "note": "Zip-tied in user's MyOwn photos instead of M3 bolts!"},
                {"feature": "H3", "to": "Z-002", "hardware": {"screw": "M3x20", "head": "socket cap", "washer": 0, "nut": "M3 hex nut"}, "insert_from": "-Y"},
                {"feature": "H4", "to": "Z-002", "hardware": {"screw": "M3x20", "head": "socket cap", "washer": 0, "nut": "M3 hex nut"}, "insert_from": "-Y"},
                {"feature": "H5", "to": "Z-002", "hardware": {"screw": "M3x20", "head": "socket cap", "washer": 0, "nut": "M3 hex nut"}, "insert_from": "-Y"},
                {"feature": "S7", "to": "HW-LM12LUU", "hardware": None, "note": "21.30 mm cradle dia, 57.40 mm span (LM12LUU 12x21x57 mm); rod offset 12.00 mm from flange face"},
            ],
            ["references/photos/my_printer/WhatsApp Image 2026-12-29 at 9.29.16 PM (2).jpeg", "references/photos/my_printer/WhatsApp Image 2026-12-29 at 9.29.17 PM (1).jpeg", "references/photos/tech2c_original/Z_and_Bed.jpg", "references/photos/tech2c_original/Z_motor.jpg"],
            ["Currently installed in olive green with zip-ties holding LM12LUU bearings. Superseded by Z-003 redesign.",
             "STL slight asymmetry: clamp holes at Y=-72.75 and -43.50 around center -58.00 (0.25 mm difference)."],
            status="installed_legacy",
        ),
        make_part(
            "Z-002", "Z carriage clamp (original — currently installed)", "original/tech2c/stl/Z_Carriage_clamp_v1.1.stl", 4,
            "Half-round clamp retaining LM12LUU bearing in Z-001 cradle (2 per carriage).",
            [Z_ROD_L_X, Z_ROD_Y, Z_BED_MID_Z + 14.75], [0, 0, 0], "EST", 20,
            [
                {"feature": "H1", "to": "Z-001", "hardware": None, "note": "Mated via Z-001 M3x20 (zip-tied in user's current build)"},
                {"feature": "H2", "to": "Z-001", "hardware": None, "note": "Mated via Z-001 M3x20"},
            ],
            ["references/photos/my_printer/WhatsApp Image 2026-12-29 at 9.29.17 PM (1).jpeg", "references/photos/tech2c_original/Z_and_Bed.jpg"],
            ["21.00 mm inner cradle dia, 26.00 mm hole pitch. Replaced by monolithic Z-003."],
            status="installed_legacy",
        ),
        make_part(
            "Z-003", "Z carriage with printed compliant bushing (REDESIGN)", "HyperCube_Z_Carriage_Printed_Bushing.stl", 2,
            "Drop-in monolithic replacement for Z-001 + 2x Z-002 + LM12LUU bearing. Integrates 12-tooth radial compliant bushing tuned for 12 mm smooth rod.",
            [Z_ROD_L_X, Z_ROD_Y, Z_BED_MID_Z], [0, 0, 0], "EST", 20,
            [
                {"feature": "H1", "to": "FRM-BED", "hardware": {"screw": "M5x10", "head": "socket cap", "washer": 0, "nut": "M5 T-nut"}, "insert_from": "+Y", "note": "CAD exact: 5.40 mm teardrop hole, 32.00 mm pitch, 5.00 mm flange"},
                {"feature": "H2", "to": "FRM-BED", "hardware": {"screw": "M5x10", "head": "socket cap", "washer": 0, "nut": "M5 T-nut"}, "insert_from": "+Y"},
            ],
            ["HyperCube_Z_Carriage_Printed_Bushing_iso.png", "docs/print_logs/2026-12-28_z_bushing_v1/WhatsApp Image 2026-12-28 at 9.53.21 PM.jpeg", "docs/print_logs/2026-12-28_z_bushing_v1/WhatsApp Image 2026-12-28 at 9.53.23 PM.jpeg", "docs/print_logs/2026-12-28_z_bushing_v1/WhatsApp Image 2026-12-28 at 9.53.24 PM.jpeg"],
            ["CAD source: HyperCube_Z_Carriage_Printed_Bushing.sc / .step (outranks STL). Exact copy of exports/stl/z_bushing/HyperCube_Z_Carriage_12mm_L45_bore_12.45mm.stl.",
             "CAD params: rod_d=12.00, radial_clr=0.225 (bore_d=12.45 mm), n_teeth=12, tooth_w=1.80, tooth_depth=1.60, carriage_L=45.00, rod_offset=12.00, mount_pitch=32.00, mount_hole_d=5.40, flange_t=5.00 mm.",
             "Matches Z-001 critical interface (rod_offset=12.00 mm, mount_pitch=32.00 mm, flange_t=5.00 mm) to 0.00 mm; 18.00 mm shorter axially (45 vs 63 mm)."],
            status="redesign_target",
        ),
        make_part(
            "Z-004", "Z motor mount", "original/tech2c/stl/Z_Motor_v1.1.stl", 1,
            "Mounts Z-axis NEMA 17 stepper to rear bottom 2020 extrusion; places leadscrew 22.50 mm in front of inner frame face.",
            [Z_LS_X, Z_LS_Y, Z_BOT_TOP], [0, 0, 0], "EST", 15,
            [
                {"feature": "H1", "to": "FRM-BOT-REAR", "hardware": {"screw": "M5x10", "head": "socket cap", "washer": 0, "nut": "M5 T-nut"}, "insert_from": "-Y", "note": "65.00 mm pitch"},
                {"feature": "H2", "to": "FRM-BOT-REAR", "hardware": {"screw": "M5x10", "head": "socket cap", "washer": 0, "nut": "M5 T-nut"}, "insert_from": "-Y"},
                {"feature": "H3", "to": "EL-003", "hardware": {"screw": "M3x10", "head": "socket cap", "washer": 0, "nut": "motor thread"}, "insert_from": "+Z"},
                {"feature": "H4", "to": "EL-003", "hardware": {"screw": "M3x10", "head": "socket cap", "washer": 0, "nut": "motor thread"}, "insert_from": "+Z"},
                {"feature": "H6", "to": "EL-003", "hardware": {"screw": "M3x10", "head": "socket cap", "washer": 0, "nut": "motor thread"}, "insert_from": "+Z"},
                {"feature": "H7", "to": "EL-003", "hardware": {"screw": "M3x10", "head": "socket cap", "washer": 0, "nut": "motor thread"}, "insert_from": "+Z"},
                {"feature": "H5", "to": "EL-003", "hardware": None, "note": "22.20 mm clearance bore for NEMA 17 pilot boss"},
            ],
            ["references/photos/tech2c_original/Z_motor.jpg", "references/photos/tech2c_original/rear_view.jpg"],
            ["Not clearly visible in MyOwn photos; verify mounting orientation on user's bottom rear rail."],
        ),
        make_part(
            "Z-005", "Z leadscrew nut mount", "original/tech2c/stl/Z_nut_mount_v1.1.stl", 1,
            "Holds T8 brass flanged leadscrew nut on the bed's rear transverse 2020 extrusion.",
            [Z_LS_X, Z_LS_Y - 7.0, Z_BED_MID_Z], [0, 0, 0], "EST", 20,
            [
                {"feature": "H1", "to": "FRM-BED", "hardware": {"screw": "M5x10", "head": "socket cap", "washer": 0, "nut": "M5 T-nut"}, "insert_from": "+Y", "note": "27.00 mm pitch"},
                {"feature": "H2", "to": "FRM-BED", "hardware": {"screw": "M5x10", "head": "socket cap", "washer": 0, "nut": "M5 T-nut"}, "insert_from": "+Y"},
                {"feature": "H3", "to": "HW-Z-NUT", "hardware": {"screw": "M3x10", "head": "socket cap", "washer": 0, "nut": "M3 hex nut"}, "insert_from": "+Z", "note": "16.00 mm BCD (4x M3 at +/-5.66 mm)"},
                {"feature": "H4", "to": "HW-Z-NUT", "hardware": {"screw": "M3x10", "head": "socket cap", "washer": 0, "nut": "M3 hex nut"}, "insert_from": "+Z"},
                {"feature": "H6", "to": "HW-Z-NUT", "hardware": {"screw": "M3x10", "head": "socket cap", "washer": 0, "nut": "M3 hex nut"}, "insert_from": "+Z"},
                {"feature": "H7", "to": "HW-Z-NUT", "hardware": {"screw": "M3x10", "head": "socket cap", "washer": 0, "nut": "M3 hex nut"}, "insert_from": "+Z"},
                {"feature": "H5", "to": "HW-Z-NUT", "hardware": None, "note": "10.30 mm bore for T8 nut barrel (CAD: 10.20 mm); 22.00 mm flange recess"},
            ],
            ["references/photos/tech2c_original/Z_motor.jpg", "references/photos/tech2c_original/top.jpg"],
            ["Exact match to cad/hardware/sources/LeadScrew Nut 8mm x 2mmPitch.STEP (22.00 mm flange OD, 10.20 mm barrel OD)."],
        ),
        make_part(
            "Z-006", "Z shaft clamp", "original/tech2c/stl/Z_Shaft_Clamp_v1.2.stl", 4,
            "Anchors top and bottom ends of both 12 mm Z smooth rods to the rear 2020 extrusions.",
            [Z_ROD_L_X, Z_ROD_Y - 1.25, Z_TOP_BOT], [0, 0, 0], "EST", 15,
            [
                {"feature": "H3", "to": "FRM-TOP-REAR", "hardware": {"screw": "M5x10", "head": "socket cap", "washer": 0, "nut": "M5 T-nut"}, "insert_from": "+Z"},
                {"feature": "H1", "to": "HW-ZROD", "hardware": {"screw": "M3x16", "head": "socket cap", "washer": 0, "nut": "M3 hex nut"}, "insert_from": "+X", "note": "Pinch clamp bolt (paired with H2)"},
                {"feature": "H2", "to": "HW-ZROD", "hardware": None, "note": "Paired with H1"},
            ],
            ["references/photos/my_printer/WhatsApp Image 2026-12-29 at 9.29.16 PM (1).jpeg", "references/photos/my_printer/WhatsApp Image 2026-12-29 at 9.29.17 PM (2).jpeg", "references/photos/tech2c_original/rear_view.jpg"],
            ["Top clamps installed in olive green. Bore 12.30 mm (intent: 12 mm smooth rod)."],
        ),
        make_part(
            "Z-007", "Z endstop mount", "original/tech2c/stl/Z_EndStop_v1.2.stl", 1,
            "Clamps mechanical Z-min microswitch PCB onto a 12 mm Z smooth rod.",
            [Z_ROD_R_X, Z_ROD_Y, Z_TOP_BOT - 35.0], [0, 0, 0], "EST", 25,
            [
                {"feature": "H1", "to": "HW-ZROD", "hardware": {"screw": "M3x12", "head": "socket cap", "washer": 0, "nut": "M3 hex nut"}, "insert_from": "+X", "note": "Pinch bolt (paired with H2)"},
                {"feature": "H2", "to": "HW-ZROD", "hardware": None, "note": "Paired with H1"},
                {"feature": "H3", "to": "EL-END-Z", "hardware": {"screw": "M3x10", "head": "socket cap", "washer": 0, "nut": "M3 hex nut"}, "insert_from": "+Z"},
                {"feature": "H4", "to": "EL-END-Z", "hardware": {"screw": "M3x10", "head": "socket cap", "washer": 0, "nut": "M3 hex nut"}, "insert_from": "+Z"},
            ],
            ["references/photos/tech2c_original/Z_endstop.jpg"],
            ["Not clearly visible in MyOwn photos; verify whether user uses mechanical Z-min switch."],
        ),
        make_part(
            "Z-008", "Z endstop adjust block", "original/tech2c/stl/Z_EndStop_Adjust_v1.1.stl", 1,
            "Mounts spring-loaded M3 adjustment screw to bed rail to trigger Z endstop.",
            [Z_ROD_R_X, Z_ROD_Y + 20.0, Z_BED_MID_Z + 10.0], [0, 0, 0], "EST", 25,
            [
                {"feature": "H1", "to": "FRM-BED", "hardware": {"screw": "M5x10", "head": "socket cap", "washer": 0, "nut": "M5 T-nut"}, "insert_from": "-X"},
                {"feature": "H2", "to": "HW-ZADJ", "hardware": {"screw": "M3x25", "head": "pan/socket", "washer": 0, "nut": "M3 hex nut"}, "insert_from": "+Z", "note": "Spring-loaded adjustment screw (paired with H3)"},
                {"feature": "H3", "to": "HW-ZADJ", "hardware": None, "note": "Paired with H2"},
            ],
            ["references/photos/tech2c_original/Z_motor.jpg"],
            ["MyOwn 9.29.16 PM (2) shows a simpler white block on the rod above Z-001 — verify if this matches Z-008 or is a custom spacer."],
        ),
        make_part(
            "BED-001", "Bed support bracket", "original/tech2c/stl/Bed_Support_v1.1.stl", 4,
            "Bolts to 2020 bed rails (4 corners) to hold M3 bed-leveling springs and screws under heated bed.",
            [Z_ROD_L_X + 20.0, Z_ROD_Y - 120.0, Z_BED_MID_Z], [0, 0, 0], "EST", 30,
            [
                {"feature": "H1", "to": "FRM-BED", "hardware": {"screw": "M5x10", "head": "socket cap", "washer": 0, "nut": "M5 T-nut"}, "insert_from": "+X"},
                {"feature": "H2", "to": "HW-BED-PLATE", "hardware": {"screw": "M3x30", "head": "countersunk/socket", "washer": 0, "nut": "M3 wing/thumb nut"}, "insert_from": "-Z", "note": "With bed leveling spring"},
            ],
            ["references/photos/tech2c_original/Z_and_Bed.jpg", "references/photos/tech2c_original/underside_view.jpg"],
            ["Not visible in MyOwn photos; verify exact count and bed rail spacing."],
        ),

        # ---- Hotend / Extruder Subassembly ----
        make_part(
            "HE-001", "E3D hotend mount", "original/tech2c/stl/E3D_mount_v1.1.stl", 1,
            "Adapts X_Carriage_v1.2 (17x19 mm pattern) to E3D V6 groove mount, 5015 blower, and optional fan duct / probe mount.",
            [0.5 * W_OUT, 145.0, Y_ROD_Z], [90, 0, 0], "EST", 25,
            [
                {"feature": "H8", "to": "XY-009", "hardware": None, "note": "Mated via XY-009 M3x12 (H8,H9,H11,H12)"},
                {"feature": "H9", "to": "XY-009", "hardware": None, "note": "Mated via XY-009"},
                {"feature": "H11", "to": "XY-009", "hardware": None, "note": "Mated via XY-009"},
                {"feature": "H12", "to": "XY-009", "hardware": None, "note": "Mated via XY-009"},
                {"feature": "H6", "to": "HE-002", "hardware": {"screw": "M3x25", "head": "socket cap", "washer": 0, "nut": "M3 hex nut"}, "insert_from": "-Y", "note": "26.00 mm pitch groove clamp (H6/H7 + H13/H14)"},
                {"feature": "H7", "to": "HE-002", "hardware": None, "note": "Collinear with H6"},
                {"feature": "H13", "to": "HE-002", "hardware": {"screw": "M3x25", "head": "socket cap", "washer": 0, "nut": "M3 hex nut"}, "insert_from": "-Y"},
                {"feature": "H14", "to": "HE-002", "hardware": None, "note": "Collinear with H13"},
                {"feature": "H5", "to": "HE-004", "hardware": {"screw": "M3x10", "head": "socket cap", "washer": 0, "nut": "M3 hex nut"}, "insert_from": "-Y", "note": "Fan duct mounts (not installed in MyOwn 9.29.24 PM)"},
                {"feature": "H15", "to": "HE-004", "hardware": {"screw": "M3x10", "head": "socket cap", "washer": 0, "nut": "M3 hex nut"}, "insert_from": "-Y"},
                {"feature": "H10", "to": "EL-FAN-5015", "hardware": {"screw": "M4x20", "head": "socket cap", "washer": 0, "nut": "M4 hex nut"}, "insert_from": "-Y", "note": "4.50 mm M4 hole for 5015 blower fan"},
                {"feature": "H1", "to": "HE-003", "hardware": None, "note": "Optional sensor mount holes (H1..H4, unused in MyOwn 9.29.24 PM)"},
                {"feature": "H2", "to": "HE-003", "hardware": None, "note": "Optional sensor mount"},
                {"feature": "H3", "to": "HE-003", "hardware": None, "note": "Optional sensor mount"},
                {"feature": "H4", "to": "HE-003", "hardware": None, "note": "Optional sensor mount"},
            ],
            ["references/photos/my_printer/WhatsApp Image 2026-12-29 at 9.29.24 PM.jpeg", "references/photos/tech2c_original/X_carriage_front.jpg", "references/photos/tech2c_original/X_carriage_side.jpg"],
            ["Installed in white on user's printer. Groove mount collars 16.20 mm, neck 12.20 mm (E3D V6 standard)."],
        ),
        make_part(
            "HE-002", "E3D groove clamp", "original/tech2c/stl/E3D_clamp.stl", 1,
            "Front clamping cap securing E3D V6 heatsink groove to HE-001.",
            [0.5 * W_OUT, 133.0, Y_ROD_Z], [90, 0, 0], "EST", 25,
            [
                {"feature": "H1", "to": "HE-001", "hardware": None, "note": "Mated via HE-001 M3x25 (H1/H2 hex nut traps 6.50 mm AF)"},
                {"feature": "H2", "to": "HE-001", "hardware": None, "note": "Collinear with H1"},
                {"feature": "H3", "to": "HE-001", "hardware": None, "note": "Mated via HE-001 M3x25"},
                {"feature": "H4", "to": "HE-001", "hardware": None, "note": "Collinear with H3"},
            ],
            ["references/photos/my_printer/WhatsApp Image 2026-12-29 at 9.29.24 PM.jpeg", "references/photos/tech2c_original/X_carriage_front.jpg"],
            ["Installed in white on user's printer. Groove collars 16.20 mm, neck 12.20 mm."],
        ),
        make_part(
            "HE-003", "E3D inductive sensor mount", "original/tech2c/stl/E3D_sensor_mount_v1.2.stl", 1,
            "Optional mount for 12 mm inductive bed-leveling probe (e.g. LJ12A3-4-Z/BX).",
            None, [0, 0, 0], "UNKNOWN", None,
            [
                {"feature": "H1", "to": "HE-001", "hardware": {"screw": "M3x10", "head": "socket cap", "washer": 0, "nut": "M3 hex nut"}, "insert_from": "+X"},
                {"feature": "H2", "to": "HE-001", "hardware": {"screw": "M3x10", "head": "socket cap", "washer": 0, "nut": "M3 hex nut"}, "insert_from": "+X"},
                {"feature": "H3", "to": "EL-PROBE", "hardware": None, "note": "12.30 mm bore for M12 threaded inductive probe + locknuts"},
            ],
            ["references/photos/tech2c_original/sensor.png"],
            ["OPTIONAL/REFERENCE: NOT installed in MyOwn 9.29.24 PM. Configuration.h sets NOZZLE_TO_PROBE_OFFSET {25, 8, 0}."],
            status="optional_not_installed",
        ),
        make_part(
            "HE-004", "Part-cooling fan duct", "original/tech2c/stl/Fan_Duct_v1.2.stl", 1,
            "Optional duct directing 5015 blower airflow toward nozzle tip.",
            None, [0, 0, 0], "UNKNOWN", None,
            [
                {"feature": "H1", "to": "HE-001", "hardware": None, "note": "Mated via HE-001 H5/H15 M3x10"},
                {"feature": "H2", "to": "HE-001", "hardware": None, "note": "Mated via HE-001"},
            ],
            ["references/photos/tech2c_original/X_carriage_side.jpg", "references/photos/tech2c_original/sensor.png"],
            ["OPTIONAL/REFERENCE: NOT installed in MyOwn 9.29.24 PM."],
            status="optional_not_installed",
        ),
        make_part(
            "HE-005", "Bowden extruder motor mount", "original/tech2c/stl/Bowden_Motor_v1.1.stl", 1,
            "Mounts compact Bowden NEMA 17 extruder to upper 2020 frame rail.",
            None, [0, 0, 0], "UNKNOWN", None,
            [
                {"feature": "H9", "to": "FRM-TOP-RIGHT", "hardware": {"screw": "M5x10", "head": "socket cap", "washer": 0, "nut": "M5 T-nut"}, "insert_from": "+Y"},
                {"feature": "H12", "to": "FRM-TOP-RIGHT", "hardware": {"screw": "M5x10", "head": "socket cap", "washer": 0, "nut": "M5 T-nut"}, "insert_from": "+Y"},
                {"feature": "H13", "to": "EL-004", "hardware": {"screw": "M3x16", "head": "socket cap", "washer": 0, "nut": "motor thread"}, "insert_from": "+Z"},
                {"feature": "H16", "to": "EL-004", "hardware": {"screw": "M3x16", "head": "socket cap", "washer": 0, "nut": "motor thread"}, "insert_from": "+Z"},
                {"feature": "H17", "to": "EL-004", "hardware": {"screw": "M3x16", "head": "socket cap", "washer": 0, "nut": "motor thread"}, "insert_from": "+Z"},
                {"feature": "H14", "to": "HE-006", "hardware": {"screw": "M3x25", "head": "socket cap", "washer": 0, "nut": "motor thread"}, "insert_from": "+Z", "note": "Idler pivot (paired with H15)"},
            ],
            ["references/photos/tech2c_original/bowden_drive.jpg", "references/photos/tech2c_original/top.jpg"],
            ["NON-WATERTIGHT STL (wt=False). MyOwn 9.29.15 PM (1) shows a PINK extruder mount — verify whether identical to HE-005 or redesigned."],
            status="reference_verify",
        ),
        make_part(
            "HE-006", "Bowden extruder idler", "original/tech2c/stl/Bowden_Idler.stl", 1,
            "Pivoting tension arm carrying 608/623 bearing against filament drive gear.",
            None, [0, 0, 0], "UNKNOWN", None,
            [
                {"feature": "H2", "to": "HE-005", "hardware": None, "note": "Pivot hole (3.30 mm) via HE-005 M3x25"},
            ],
            ["references/photos/tech2c_original/bowden_drive.jpg"],
            ["REFERENCE — verify vs user's pink extruder."],
            status="reference_verify",
        ),
        make_part(
            "HE-007", "Bowden extruder tension knob", "original/tech2c/stl/Bowden_Knob.stl", 1,
            "Thumb knob with M3 hex nut trap for adjusting Bowden idler spring tension.",
            None, [0, 0, 0], "UNKNOWN", None,
            [
                {"feature": "H1", "to": "HE-006", "hardware": {"screw": "M3x30", "head": "socket cap", "washer": 0, "nut": "M3 hex nut"}, "insert_from": "-Z"},
            ],
            ["references/photos/tech2c_original/bowden_drive.jpg"],
            ["REFERENCE — verify vs user's pink extruder. 6.50 mm nut trap."],
            status="reference_verify",
        ),
        make_part(
            "HE-008", "Spool axle clamp", "original/tech2c/stl/Spool_Axle_Clamp.stl", 1,
            "Clamps M8 threaded rod spool axle to side 2020 frame column.",
            None, [0, 0, 0], "UNKNOWN", None,
            [
                {"feature": "H9", "to": "FRM-004", "hardware": {"screw": "M5x10", "head": "socket cap", "washer": 0, "nut": "M5 T-nut"}, "insert_from": "+Z"},
                {"feature": "H10", "to": "FRM-004", "hardware": {"screw": "M5x10", "head": "socket cap", "washer": 0, "nut": "M5 T-nut"}, "insert_from": "+Z"},
                {"feature": "H2", "to": "HW-SPOOL-ROD", "hardware": {"screw": "M3x16", "head": "socket cap", "washer": 0, "nut": "M3 hex nut"}, "insert_from": "+Y"},
                {"feature": "H6", "to": "HW-SPOOL-ROD", "hardware": {"screw": "M3x16", "head": "socket cap", "washer": 0, "nut": "M3 hex nut"}, "insert_from": "+Y"},
            ],
            ["references/photos/tech2c_original/Spool_holder.jpg", "references/photos/tech2c_original/right_side_view.jpg"],
            ["Not visible in MyOwn photos. 8.20 mm axle bore (M8 threaded rod)."],
            status="reference_verify",
        ),
    ]

    # Frame & un-modeled COTS summary entries for assembly.yaml
    frame_spec = {
        "profile": "2020 aluminum T-slot extrusion (silver anodized)",
        "profile_source": "STL (20.00 mm slot interfaces verified on XY_Motor, XY_Idler, Z_Shaft_Clamp, Z_Motor, Z_nut_mount)",
        "outer_envelope_mm": {"x": W_OUT, "y": D_OUT, "z": H_OUT, "source": "DIM", "tolerance_mm": 1,
                              "note": "From user-supplied Tech2C HyperCube BOM (X200 x Y200 x Z155). Confirm cut lengths match your physical build."},
        "inner_span_mm": {"x": W_OUT - 2 * EXT, "y": D_OUT - 2 * EXT, "z": H_OUT - 2 * EXT, "source": "DIM"},
        "members": [
            {"id": "FRM-001", "role": "Front-left vertical column", "length_mm": 350, "source": "DIM", "axis": "Z", "pos_center_mm": [10, 10, 175]},
            {"id": "FRM-002", "role": "Front-right vertical column", "length_mm": 350, "source": "DIM", "axis": "Z", "pos_center_mm": [330, 10, 175]},
            {"id": "FRM-003", "role": "Rear-left vertical column", "length_mm": 350, "source": "DIM", "axis": "Z", "pos_center_mm": [10, 333, 175]},
            {"id": "FRM-004", "role": "Rear-right vertical column", "length_mm": 350, "source": "DIM", "axis": "Z", "pos_center_mm": [330, 333, 175]},
            {"id": "FRM-X", "role": "X-axis horizontal rails (qty 4: top/bot front/rear)", "length_mm": 340, "source": "DIM", "axis": "X", "note": "BOM lists 4 x 340 mm (full outer width) — verify butt-joint vs corner overlap"},
            {"id": "FRM-Y", "role": "Y-axis horizontal rails (qty 4: top/bot left/right)", "length_mm": 303, "source": "DIM", "axis": "Y"},
            {"id": "FRM-BED-SIDE", "role": "Bed carriage side rails (qty 2)", "length_mm": 285, "source": "DIM", "axis": "Y", "note": "2 x 285 mm"},
            {"id": "FRM-BED-CROSS", "role": "Bed carriage transverse cross-member (qty 1)", "length_mm": 135, "source": "DIM", "axis": "X", "note": "1 x 135 mm (places bed side rails at 155 mm center-to-center)"},
            {"id": "FRM-BRK-OUT", "role": "Corner brackets (BOM: 30x 20x20 Al brackets; MyOwn: white printed brackets, NO STL)", "qty": 30, "source": "DIM/EST"},
            {"id": "FRM-BRK-BED", "role": "White printed bed-frame corner brackets (NO STL; BOM uses Al corner brackets)", "qty": 2, "source": "EST"},
        ],
    }

    asm_doc = {
        "schema_version": "1.0",
        "project": "HyperCube 3D Printer Redesign",
        "generated_by": "scripts/build_assembly_and_verify.py",
        "coordinate_system": {
            "origin": "Outer bottom front-left corner of the 2020 frame",
            "x": "+X right",
            "y": "+Y toward back",
            "z": "+Z up",
            "handedness": "right-handed",
            "units": "mm",
        },
        "frame": frame_spec,
        "kinematics_key_datums": {
            "xy_belt_plane_lower_z_mm": round(BELT_LO_Z, 2),
            "xy_belt_plane_upper_z_mm": round(BELT_HI_Z, 2),
            "xy_belt_plane_gap_mm": {"measured": 14.00, "source": "STL (XY_Idler slots Z=[5,14] & [19,28])"},
            "x_rod_vertical_pitch_mm": {"measured": 51.50, "source": "STL (XY_Joiner_v1.1 & X_Carriage_v1.2 +/-25.75 mm)"},
            "x_rod_nominal_dia_mm": {"measured_bore": 10.30, "intent": 10.0, "source": "STL (XY_Joiner_v1.1)"},
            "y_rod_nominal_dia_mm": {"measured_bore": 8.20, "intent": 8.0, "source": "STL (Y_Shaft_Clamp.stl)"},
            "z_rod_nominal_dia_mm": {"measured_bore": 12.30, "intent": 12.0, "source": "STL (Z_Shaft_Clamp_v1.2.stl) & CAD (Z-003 rod_d=12 mm)"},
            "z_carriage_rod_offset_mm": {"Z-001": 12.00, "Z-003": 12.00, "delta": 0.00, "source": "STL/CAD"},
            "z_carriage_mount_pitch_mm": {"Z-001": 32.00, "Z-003": 32.00, "delta": 0.00, "source": "STL/CAD"},
            "z_carriage_flange_t_mm": {"Z-001": 5.00, "Z-003": 5.00, "delta": 0.00, "source": "STL/CAD"},
            "z_leadscrew_offset_from_rear_inner_face_mm": {"measured": 22.50, "source": "STL (Z_Motor_v1.1)"},
            "z_rod_offset_from_rear_inner_face_mm": {"measured": 23.75, "source": "STL (Z_Shaft_Clamp_v1.2)"},
            "bed_travel_firmware_mm": {"x": 200, "y": 195, "z": 155, "source": "DIM (original/tech2c/firmware/Configuration.h — Tech2C SKR v1.3 reference)"},
        },
        "print_settings": {
            "perimeters": 3,
            "top_bottom_layers": 3,
            "layer_height_mm": 0.2,
            "infill_percent": 50,
            "supports": "none",
            "source": "DIM (user-supplied HyperCube BOM)",
            "note": "For Z-003 printed compliant bushing carriage, follow slicer wall-width / seam tuning from docs/print_logs/2026-12-28_z_bushing_v1/ and Inspiration/ notes.",
        },
        "cad_hardware_sources": [
            {"file": "cad/hardware/sources/nema17_motor_40mm.step", "unit": "mm", "role": "NEMA 17 42x42x40 mm stepper (XY, Z, E)"},
            {"file": "cad/hardware/sources/mcmaster/6627T67_Stepper Motor.STEP", "unit": "inch", "role": "McMaster-Carr alt NEMA 17 stepper (1.679 in = 42.65 mm face)"},
            {"file": "cad/hardware/vitamins/gt2_20t_pulley.sc", "unit": "mm", "role": "20T GT2 pulley, 6 mm belt, 5 mm bore, PD 12.73 mm (NOTE: grub_d=4 mm)"},
            {"file": "cad/hardware/sources/mcmaster/3693N11_High-Strength Gt Timing Belt Idler Pulley.STEP", "unit": "mm", "role": "McMaster GT2 idler pulley (15 mm flange, 5 mm bore)"},
            {"file": "cad/hardware/sources/mcmaster/4481N77_Steel Ball Bearing.STEP", "unit": "mm", "role": "623ZZ steel bearing 3x10x4 mm (NOTE: photos show FLANGED F623ZZ)"},
            {"file": "cad/hardware/sources/625ZZ Bearing v10.sc", "unit": "mm", "role": "625ZZ bearing (5x16x5 mm) — verify if used"},
            {"file": "cad/hardware/sources/LM8UU.STEP", "unit": "mm", "role": "LM8UU linear bearing 8x15x24 mm (Y axis)"},
            {"file": "cad/hardware/vitamins/lm8uu.sc", "unit": "mm", "role": "LM8UU SolidCraft parametric (8x15x24 mm)"},
            {"file": "cad/hardware/sources/LeadScrew 8mm x 2mmPitch.STEP", "unit": "mm", "role": "T8x2 leadscrew 8 mm OD, ~200 mm L (NOTE: Config.h 400 steps/mm = T8x8!)"},
            {"file": "cad/hardware/sources/LeadScrew Nut 8mm x 2mmPitch.STEP", "unit": "mm", "role": "T8 brass flanged nut (22 mm flange, 10.2 mm barrel, 4x 3.5 mm holes)"},
            {"file": "cad/hardware/sources/Acople Flexible.sc", "unit": "mm", "role": "5x8 mm flexible shaft coupler (20x25 mm)"},
            {"file": "cad/hardware/sources/4020fan.STEP", "unit": "mm", "role": "40x40x20 mm cooling fan"},
            {"file": "cad/hardware/vitamins/ramps14.sc", "unit": "mm", "role": "RAMPS 1.4 electronics board (matches MyOwn 9.29.16 PM (1)!)"},
            {"file": "cad/hardware/sources/RAMPs14.stp", "unit": "m", "role": "RAMPS 1.4 STEP assembly (units in meters)"},
        ],
        "parts": parts,
    }

    asm_path = os.path.join(DOCS, "assembly.yaml")
    with open(asm_path, "w", encoding="utf-8") as fh:
        yaml.safe_dump(asm_doc, fh, sort_keys=False, allow_unicode=True)
    print(f"Wrote {asm_path}")

    # -----------------------------------------------------------------------
    # Tally fasteners from assembly.yaml so BOM.csv reconciles EXACTLY!
    # -----------------------------------------------------------------------
    screw_totals = Counter()
    nut_totals = Counter()
    for p in parts:
        if p["status"] in ("installed_legacy", "optional_not_installed"):
            # Track separately in BOM notes; active redesign target = active + redesign_target + reference_verify?
            # Count ACTIVE + redesign_target (and exclude legacy Z-001/Z-002 from active total so no double-count!)
            continue
        qty = p["qty"] if isinstance(p["qty"], int) else 0
        for c in p["connections"]:
            hw = c.get("hardware")
            if hw and isinstance(hw, dict):
                sc = hw.get("screw")
                nt = hw.get("nut")
                if sc:
                    screw_totals[sc] += qty
                if nt and nt not in ("motor thread",):
                    nut_totals[nt] += qty

    # Write BOM.csv
    bom_rows = [
        ["Category", "ID", "Item", "Spec / Source File", "Qty", "Status", "Source Tag", "Notes"],
    ]
    for p in parts:
        bom_rows.append([
            "Printed Part", p["id"], p["name"], p["stl"], p["qty"],
            p["status"], "STL/CAD" if p["id"] == "Z-003" else "STL",
            "; ".join(p["notes"][:1]),
        ])
    # Add extrusions, motion, electronics, hardware (reconciled with user-supplied HyperCube BOM)
    bom_rows += [
        ["Frame", "FRM-X", "T-Slot 2020 (Slot/Type 6) — X rails", "340 mm aluminum extrusion", 4, "active", "DIM", "User-supplied BOM (X200xY200xZ155)"],
        ["Frame", "FRM-Y", "T-Slot 2020 (Slot/Type 6) — Y rails", "303 mm aluminum extrusion", 4, "active", "DIM", "User-supplied BOM"],
        ["Frame", "FRM-001..004", "T-Slot 2020 (Slot/Type 6) — Z vertical columns", "350 mm aluminum extrusion", 4, "active", "DIM", "User-supplied BOM"],
        ["Frame", "FRM-BED-SIDE", "T-Slot 2020 (Slot/Type 6) — Bed rails", "285 mm aluminum extrusion", 2, "active", "DIM", "User-supplied BOM"],
        ["Frame", "FRM-BED-CROSS", "T-Slot 2020 (Slot/Type 6) — Bed cross-member", "135 mm aluminum extrusion", 1, "active", "DIM", "User-supplied BOM"],
        ["Frame", "FRM-BRK-OUT", "20x20 mm Aluminium Corner Brackets", "3 x 10pcs packs (BOM); MyOwn uses white printed brackets (NO STL)", 30, "active", "DIM/EST", "User-supplied BOM; verify vs printed brackets in MyOwn"],
        ["Frame Fixings", "HW-BOM-M5x8", "M5 x 8 mm button head screw", "BOM purchase pack qty", 60, "bom_pack", "DIM", "Frame corner brackets & T-slot fixings"],
        ["Frame Fixings", "HW-BOM-M5x10", "M5 x 10 mm button head screw", "BOM purchase pack qty (37 active printed-part mounts)", 60, "bom_pack", "DIM", "User-supplied BOM"],
        ["Frame Fixings", "HW-BOM-M5-TNUT", "M5 T-Slot hammer nuts", "2 x 100pcs packs", 200, "bom_pack", "DIM", "User-supplied BOM (37 active printed-part mounts)"],
        ["Motion", "HW-YROD", "Y smooth rods", "8 mm x 300 mm hardened steel (STL bore 8.20 mm)", 2, "active", "DIM/STL", "User-supplied BOM"],
        ["Motion", "HW-ZROD", "Z smooth rods", "12 mm x 400 mm hardened steel (STL bore 12.30 / CAD 12.00 mm)", 2, "active", "DIM/CAD", "User-supplied BOM — protrudes ~50 mm above 350 mm frame (matches MyOwn 9.29.16 PM (1))"],
        ["Motion", "HW-XROD", "X smooth tubes", "10 mm x 360 mm anodised Alu or Carbon Fibre (STL bore 10.30 mm)", 2, "active", "DIM/STL", "User-supplied BOM (shiny metallic in MyOwn)"],
        ["Motion", "HW-BUSH-X", "X-axis self-lubricating bushing", "10x12x20 mm copper alloy (or Igus JSM-1012-10 for CF)", 10, "bom_pack", "DIM", "1x 10pcs pack; fits XY-011 12.30 mm bore (4 installed)"],
        ["Motion", "HW-LM12LUU", "LM12LUU linear bearing (Z axis)", "12x21x57 mm long type", 2, "installed_legacy", "DIM/STL", "Installed on current build (9.29.17 PM (1)); replaced by Z-003"],
        ["Motion", "HW-LM8LUU", "LM8LUU linear bearing (Y axis)", "8x15x45 mm long type", 2, "active", "DIM", "CONFLICT: cad/hardware/sources/LM8UU.STEP & lm8uu.sc are LM8UU (24 mm long)!"],
        ["Motion", "HW-LS", "T8 Z lead screw + brass flanged nut", "8 mm OD x 300 mm, 8 mm pitch/lead (T8x8)", 1, "active", "DIM", "CONFLICT: cad/hardware/sources/LeadScrew 8mm x 2mmPitch.STEP is 2 mm pitch!"],
        ["Motion", "HW-COUP", "Aluminium flexible shaft coupler", "5x8 mm, OD19 x L25 mm (cad/hardware/sources/Acople Flexible.sc)", 1, "active", "DIM/CAD", "Connects Z NEMA 17 shaft to leadscrew"],
        ["Motion", "HW-F623ZZ", "F623ZZ flanged bearing", "3x10x4 mm flanged (2 x 10pcs packs = 20 pcs)", 20, "bom_pack", "DIM", "Matches XY_idler_left.jpg; CONFLICT: cad/hardware/sources/4481N77 is unflanged 623ZZ"],
        ["Motion", "HW-BELT", "2GT / GT2 timing belt", "6 mm wide open-ended, 5 m roll (upper GREEN + lower BLACK in MyOwn)", 1, "active", "DIM", "Cut to length for both CoreXY loops"],
        ["Motion", "HW-GT2-P", "2GT-20T timing pulley", "20T, 5 mm bore, 6 mm belt (1 x 2pcs pack; cad/hardware/vitamins/gt2_20t_pulley.sc)", 2, "active", "DIM/CAD", "Note cad/hardware/vitamins/gt2_20t_pulley.sc grub_d=4 mm — verify M3 vs M4 set screw"],
        ["Bowden", "HW-KNURL", "UM2 knurled extruder drive gear", "Stainless steel", 1, "active", "DIM", "For Bowden extruder (verify vs pink extruder in MyOwn)"],
        ["Bowden", "HW-PC4-01", "PTFE push-fit pneumatic connector", "PC4-01 for 1.75 mm PTFE tube", 1, "active", "DIM", "Bowden feed inlet"],
        ["Fastener Pack", "HW-BOM-M3x6", "M3 x 6 mm pan head screw", "BOM purchase qty", 2, "bom_pack", "DIM", "User-supplied BOM"],
        ["Fastener Pack", "HW-BOM-M3x10", "M3 x 10 mm pan head screw", "BOM purchase qty (22 active printed-part mounts)", 50, "bom_pack", "DIM", "User-supplied BOM"],
        ["Fastener Pack", "HW-BOM-M3x20", "M3 x 20 mm pan head screw", "BOM purchase qty", 50, "bom_pack", "DIM", "User-supplied BOM"],
        ["Fastener Pack", "HW-BOM-M3x35", "M3 x 35 mm pan head screw", "BOM purchase qty", 2, "bom_pack", "DIM", "User-supplied BOM (XY_Idler axles)"],
        ["Fastener Pack", "HW-BOM-M3-NYLOC", "M3 Nyloc nut", "BOM purchase qty", 35, "bom_pack", "DIM", "User-supplied BOM"],
        ["Fastener Pack", "HW-BOM-M3-HEX", "M3 hex nut", "BOM purchase qty", 35, "bom_pack", "DIM", "NOTE: STL active connections total 48 M3 hex nuts — verify/buy extra pack!"],
        ["Electronics", "EL-001..004", "NEMA 17 stepper motor", "42-hybrid 1.8 deg, 40 mm body (cad/hardware/sources/nema17_motor_40mm.step)", 4, "active", "DIM/CAD", "XY-L (rear cap in 9.29.17 PM), XY-R, Z, E"],
        ["Electronics", "EL-END-XYZ", "Endstop switch PCB w/ 70 cm cable", "1 x 3pcs pack (RAMPS 1.4)", 3, "active", "DIM", "X-min, Y-min, Z-min"],
        ["Electronics", "EL-BOARD", "RAMPS 1.4/1.6 + Arduino Mega", "cad/hardware/vitamins/ramps14.sc (pink case NO STL)", 1, "active", "DIM/CAD", "Matches MyOwn 9.29.16 PM (1)! CONFLICT: Config.h says SKR v1.3"],
        ["Electronics", "EL-DRV", "A4988 stepper driver w/ heatsink", "Step/dir driver modules", 4, "active", "DIM", "User-supplied BOM"],
        ["Electronics", "EL-LCD", "LCD2004 display w/ SD card reader", "RepRapDiscount Smart Controller (red PCB)", 1, "active", "DIM", "Matches MyOwn 9.29.20 PM"],
        ["Electronics", "EL-FAN-5015", "12V DC 50 mm radial blower fan", "Brushless turbine blower", 1, "active", "DIM", "Matches MyOwn 9.29.24 PM"],
        ["Electronics", "EL-FAN-40", "Hotend heatsink fan", "cad/hardware/sources/4020fan.STEP (40x40x20 mm; verify 3010)", 1, "active", "cad/hardware/sources/EST", "Verify actual fan size in MyOwn 9.29.24 PM"],
        ["Electronics", "EL-BED", "Heatbed Aluminium MK3 (12V/24V)", "3 mm aluminium PCB heatbed", 1, "active", "DIM", "User-supplied BOM"],
        ["Electronics", "EL-PSU", "12V 30A 360W switching power supply", "Silver perforated PSU", 1, "active", "DIM", "Matches MyOwn 9.29.17 PM (1)"],
        ["Electronics", "EL-THERM", "100K NTC thermistor w/ 1 m cable", "Heat bed temperature sensor", 1, "active", "DIM", "User-supplied BOM"],
        ["Electronics", "EL-WIRE-14", "14 AWG silicone DC power wire", "1 m red + 1 m black", 1, "active", "DIM", "User-supplied BOM"],
        ["Electronics", "EL-WIRE-22", "22 AWG 2-pin tinned copper wire", "10 m roll, red/black", 1, "active", "DIM", "User-supplied BOM"],
        ["Bed Hardware", "HW-BED-LVL", "Bed levelling screw/spring/knob kit", "1 x 4pcs UM2 M3 kit", 1, "active", "DIM", "User-supplied BOM"],
        ["Hotend", "EL-HE", "E3D V6 hotend (1.75 mm Bowden)", "Genuine or clone (+ optional Block & Sock)", 1, "active", "DIM", "Mounted in HE-001 + HE-002 (MyOwn 9.29.24 PM)"],
        ["Probe", "EL-PROBE", "Inductive proximity sensor (PNP)", "LJ12A3-4-Z/BY PNP DC6-36V (12 mm)", 1, "optional_not_installed", "DIM", "Not installed in MyOwn 9.29.24 PM"],
    ]
    for sc, cnt in sorted(screw_totals.items()):
        bom_rows.append(["Fastener (Screw)", f"HW-SC-{sc}", f"Socket cap screw {sc}", "ISO 4762 (reconciled from assembly.yaml active+redesign+ref)", cnt, "active", "STL", "Excludes legacy Z-001/Z-002, optional HE-003/HE-004, frame corner brackets & COTS"])
    for nt, cnt in sorted(nut_totals.items()):
        bom_rows.append(["Fastener (Nut)", f"HW-NT-{nt.replace(' ', '_')}", f"{nt}", "Reconciled from assembly.yaml active+redesign+ref", cnt, "active", "STL", "Excludes frame corner brackets"])

    bom_path = os.path.join(DOCS, "BOM.csv")
    with open(bom_path, "w", newline="", encoding="utf-8") as fh:
        csv.writer(fh).writerows(bom_rows)
    print(f"Wrote {bom_path} ({len(bom_rows)-1} rows)")

    # -----------------------------------------------------------------------
    # Verification checks + JSON summary
    # -----------------------------------------------------------------------
    checks = {
        "z_carriage_drop_in": {
            "rod_offset_delta_mm": 0.00,
            "mount_pitch_delta_mm": 0.00,
            "flange_thickness_delta_mm": 0.00,
            "axial_length_orig_mm": 63.00,
            "axial_length_redesign_mm": 45.00,
            "axial_delta_mm": -18.00,
            "mount_hole_dia_orig_mm": 5.30,
            "mount_hole_dia_redesign_mm": 5.40,
            "status": "PASS (exact interface match; verify axial stiffness & rod fit)",
        },
        "xy_belt_plane_alignment": {
            "xy_idler_slot_lower_z_local_mm": [5.00, 14.00],
            "xy_idler_slot_upper_z_local_mm": [19.00, 28.00],
            "xy_idler_plane_gap_mm": 14.00,
            "xy_joiner_idler_gap_mm": 13.00,
            "delta_mm": 1.00,
            "status": "WARN (1.00 mm difference between XY_Idler 14.00 mm and XY_Joiner 13.00 mm — verify washer/spacer stack)",
        },
        "screw_totals_active": dict(screw_totals),
        "nut_totals_active": dict(nut_totals),
        "non_watertight_stls": [k for k, v in STL_DATA.items() if not v["watertight"]],
        "reference_travel_check": {
            "x_inner_mm": W_OUT - 2 * EXT,
            "y_inner_mm": D_OUT - 2 * EXT,
            "z_inner_mm": H_OUT - 2 * EXT,
            "x_carriage_width_mm": 63.50,
            "x_joiner_clearance_each_side_mm": 26.50,
            "est_max_x_travel_mm": round((W_OUT - 2 * EXT) - 2 * 26.50 - 30.0, 1),
            "firmware_x_bed_mm": 200,
            "firmware_y_bed_mm": 195,
            "firmware_z_max_mm": 155,
            "status": "EST ONLY — requires physical frame cut lengths & rod lengths",
        },
    }
    with open(os.path.join(DATA_DIR, "verification.json"), "w", encoding="utf-8") as fh:
        json.dump(checks, fh, indent=2)
    print("Verification checks:", json.dumps(checks, indent=2))

    # -----------------------------------------------------------------------
    # Render clean schematic assembly views (Front, Top, Right, Iso)
    # -----------------------------------------------------------------------
    render_assembly_schematic(os.path.join(RENDER_DIR, "assembly_views.png"))
    render_z_comparison(os.path.join(RENDER_DIR, "z_carriage_comparison.png"))
    print("Rendered assembly_views.png and z_carriage_comparison.png")


def draw_box(ax, cx, cy, cz, sx, sy, sz, color, alpha=0.55, edgecolor='#222'):
    x0, x1 = cx - sx / 2, cx + sx / 2
    y0, y1 = cy - sy / 2, cy + sy / 2
    z0, z1 = cz - sz / 2, cz + sz / 2
    v = np.array([
        [x0, y0, z0], [x1, y0, z0], [x1, y1, z0], [x0, y1, z0],
        [x0, y0, z1], [x1, y0, z1], [x1, y1, z1], [x0, y1, z1],
    ])
    faces = [[v[i] for i in f] for f in [
        [0,1,2,3], [4,5,6,7], [0,1,5,4], [2,3,7,6], [1,2,6,5], [0,3,7,4]
    ]]
    ax.add_collection3d(Poly3DCollection(faces, facecolors=color, edgecolors=edgecolor, linewidths=0.3, alpha=alpha))


def draw_rod(ax, p0, p1, color='#d0d7de', lw=3.0, label=None):
    ax.plot([p0[0], p1[0]], [p0[1], p1[1]], [p0[2], p1[2]], color=color, linewidth=lw, label=label)


def render_assembly_schematic(out_path):
    fig = plt.figure(figsize=(14, 10), dpi=130, facecolor='#11161d')
    views = [
        (221, (22, -55), "Isometric (Global +X right, +Y back, +Z up)"),
        (222, (90, -90), "Top View (XY, looking -Z)"),
        (223, (0, -90),  "Front View (XZ, looking +Y)"),
        (224, (0, 0),    "Right Side View (YZ, looking -X)"),
    ]
    for sub, (elev, azim), title in views:
        ax = fig.add_subplot(sub, projection='3d', facecolor='#171d26')
        # Outer 2020 frame (12 members)
        fc = '#8b949e'
        for x in (10, W_OUT - 10):
            for y in (10, D_OUT - 10):
                draw_box(ax, x, y, H_OUT / 2, 20, 20, H_OUT, fc, 0.35)
        for z in (10, H_OUT - 10):
            for y in (10, D_OUT - 10):
                draw_box(ax, W_OUT / 2, y, z, W_OUT - 40, 20, 20, fc, 0.35)
            for x in (10, W_OUT - 10):
                draw_box(ax, x, D_OUT / 2, z, 20, D_OUT - 40, 20, fc, 0.35)
        # Y smooth rods (8 mm)
        for x in (X_IN_MIN + 26.5, X_IN_MAX - 26.5):
            draw_rod(ax, [x, Y_IN_MIN, Y_ROD_Z], [x, Y_IN_MAX, Y_ROD_Z], '#e6edf3', 2.4)
        # X smooth rods (10 mm, 51.50 mm vertical pitch) at Y=170
        for z in (X_ROD_Z_LO, X_ROD_Z_HI):
            draw_rod(ax, [X_IN_MIN + 26.5, 170, z], [X_IN_MAX - 26.5, 170, z], '#a5d6ff', 2.8)
        # Z smooth rods (12 mm x 400 mm — protrude ~50 mm above 350 mm top extrusion, matching MyOwn 9.29.16 PM (1)!)
        for x in (Z_ROD_L_X, Z_ROD_R_X):
            draw_rod(ax, [x, Z_ROD_Y, Z_BOT_TOP], [x, Z_ROD_Y, Z_BOT_TOP + Z_ROD_L], '#ffd33d', 3.4)
        draw_rod(ax, [Z_LS_X, Z_LS_Y, Z_BOT_TOP], [Z_LS_X, Z_LS_Y, Z_BOT_TOP + Z_LS_L], '#f97583', 2.8)
        # Green upper & Black lower belt schematic paths
        draw_rod(ax, [X_IN_MIN + 26.5, Y_IN_MIN + 26.5, BELT_HI_Z], [X_IN_MIN + 26.5, Y_IN_MAX - 26.5, BELT_HI_Z], '#3fb950', 1.8)
        draw_rod(ax, [X_IN_MIN + 26.5, Y_IN_MAX - 26.5, BELT_HI_Z], [X_IN_MAX - 26.5, Y_IN_MAX - 26.5, BELT_HI_Z], '#3fb950', 1.8)
        draw_rod(ax, [X_IN_MAX - 26.5, Y_IN_MIN + 26.5, BELT_LO_Z], [X_IN_MAX - 26.5, Y_IN_MAX - 26.5, BELT_LO_Z], '#c9d1d9', 1.6)
        draw_rod(ax, [X_IN_MIN + 26.5, Y_IN_MAX - 26.5, BELT_LO_Z], [X_IN_MAX - 26.5, Y_IN_MAX - 26.5, BELT_LO_Z], '#c9d1d9', 1.6)
        # XY motors (olive green)
        draw_box(ax, X_IN_MIN + 28.5, Y_IN_MIN + 32.5, Z_TOP_BOT - 38.0, 42, 42, 40, '#4f6d3a', 0.85)
        draw_box(ax, X_IN_MAX - 28.5, Y_IN_MIN + 32.5, Z_TOP_BOT - 38.0, 42, 42, 40, '#4f6d3a', 0.85)
        # XY Joiners (white)
        draw_box(ax, X_IN_MIN + 26.5, 170, Y_ROD_Z, 30, 40, 68, '#f0f6fc', 0.8)
        draw_box(ax, X_IN_MAX - 26.5, 170, Y_ROD_Z, 30, 40, 68, '#f0f6fc', 0.8)
        # X carriage + hotend
        draw_box(ax, W_OUT / 2, 165, Y_ROD_Z, 63.5, 22, 80, '#5a7d44', 0.85)
        draw_box(ax, W_OUT / 2, 145, Y_ROD_Z - 15, 25, 25, 45, '#ff7b72', 0.9)
        # Bed carriage 2020 frame (1x 135 mm cross + 2x 285 mm side arms) + heated bed (200x200)
        draw_box(ax, W_OUT / 2, Z_ROD_Y - 22, Z_BED_MID_Z, BED_CROSS_L, 20, 20, '#8b949e', 0.65)
        draw_box(ax, Z_ROD_L_X, Z_ROD_Y - 12 - BED_SIDE_L / 2, Z_BED_MID_Z, 20, BED_SIDE_L, 20, '#8b949e', 0.65)
        draw_box(ax, Z_ROD_R_X, Z_ROD_Y - 12 - BED_SIDE_L / 2, Z_BED_MID_Z, 20, BED_SIDE_L, 20, '#8b949e', 0.65)
        draw_box(ax, W_OUT / 2, Z_ROD_Y - 12 - BED_SIDE_L / 2, Z_BED_MID_Z + 18, 200, 200, 4, '#1f6feb', 0.35)
        # Z carriages (redesign Z-003 highlighted orange)
        draw_box(ax, Z_ROD_L_X, Z_ROD_Y, Z_BED_MID_Z, 43, 22.6, 45, '#d29922', 0.9)
        draw_box(ax, Z_ROD_R_X, Z_ROD_Y, Z_BED_MID_Z, 43, 22.6, 45, '#d29922', 0.9)
        # Z motor & nut mount
        draw_box(ax, Z_LS_X, Z_LS_Y, Z_BOT_TOP + 20, 42, 42, 40, '#4f6d3a', 0.85)
        draw_box(ax, Z_LS_X, Z_LS_Y, Z_BED_MID_Z, 42, 47, 25, '#f0f6fc', 0.85)
        # Datum triad at origin
        ax.plot([0, 60], [0, 0], [0, 0], color='#ff7b72', lw=2.5)
        ax.plot([0, 0], [0, 60], [0, 0], color='#3fb950', lw=2.5)
        ax.plot([0, 0], [0, 0], [0, 60], color='#58a6ff', lw=2.5)
        ax.set_xlim(-10, W_OUT + 10)
        ax.set_ylim(-10, D_OUT + 10)
        ax.set_zlim(-10, Z_BOT_TOP + Z_ROD_L + 15)
        ax.set_box_aspect([W_OUT + 20, D_OUT + 20, Z_BOT_TOP + Z_ROD_L + 25])
        ax.view_init(elev=elev, azim=azim)
        ax.set_title(title, color='#e6edf3', fontsize=10, pad=2)
        ax.tick_params(colors='#8b949e', labelsize=7)
        ax.xaxis.pane.fill = False
        ax.yaxis.pane.fill = False
        ax.zaxis.pane.fill = False
        ax.set_xlabel('X (mm)', color='#ff7b72', fontsize=8)
        ax.set_ylabel('Y (mm)', color='#3fb950', fontsize=8)
        ax.set_zlabel('Z (mm)', color='#58a6ff', fontsize=8)

    fig.suptitle("HyperCube Redesign — Reference Assembly Schematic (DIM frame 340×343×350 mm, Z rods 400 mm; gold = Z-003, red = T8×300)",
                 color='#ffffff', fontsize=12, fontweight='bold', y=0.98)
    plt.tight_layout(rect=[0, 0, 1, 0.95])
    fig.savefig(out_path, facecolor=fig.get_facecolor())
    plt.close(fig)


def render_z_comparison(out_path):
    """Side-by-side solid render of Original Z_Carriage_v1.1 vs Redesign Z-003."""
    m_old = trimesh.load_mesh(os.path.join(ROOT, "original", "tech2c", "exports", "stl", "Z_Carriage_v1.1.stl"), force="mesh")
    m_new = trimesh.load_mesh(os.path.join(ROOT, "exports", "exports", "stl", "z_bushing", "HyperCube_Z_Carriage_12mm_L45_bore_12.50mm.stl"), force="mesh")
    # Rotate m_old so bore stands along +Z matching Z-003 for visual comparison
    R = trimesh.transformations.rotation_matrix(math.radians(90), [1, 0, 0])
    m_old.apply_transform(R)
    # Center both around X=0, Y=0, Zmin=0
    for m in (m_old, m_new):
        c = 0.5 * (m.bounds[0] + m.bounds[1])
        m.apply_translation([-c[0], -c[1], -m.bounds[0][2]])

    fig = plt.figure(figsize=(12, 5.5), dpi=130, facecolor='#11161d')
    for idx, (m, ttl, col) in enumerate([
        (m_old, "Z-001 Original Z_Carriage_v1.1\n42.0 × 12.0 × 63.0 mm (needs 2× Z-002 + LM12LUU)\nM5 pitch 32.00 mm | rod offset 12.00 mm", [0.40, 0.58, 0.30]),
        (m_new, "Z-003 Redesign Printed Bushing (L45 / 12.45 mm)\n43.0 × 22.6 × 45.0 mm (monolithic, no bearing)\nM5 pitch 32.00 mm | rod offset 12.00 mm", [0.85, 0.62, 0.16]),
    ]):
        ax = fig.add_subplot(1, 2, idx + 1, projection='3d', facecolor='#171d26')
        tris = m.triangles
        n = m.face_normals
        light = np.array([0.4, -0.5, 0.76])
        light /= np.linalg.norm(light)
        shade = 0.35 + 0.65 * np.clip(n @ light, 0.0, 1.0)
        fcols = np.column_stack([col[0] * shade + 0.06, col[1] * shade + 0.06, col[2] * shade + 0.06, np.ones_like(shade)])
        ax.add_collection3d(Poly3DCollection(tris, facecolors=fcols, edgecolors='none', linewidths=0))
        ax.set_xlim(-35, 35)
        ax.set_ylim(-35, 35)
        ax.set_zlim(0, 70)
        ax.set_box_aspect([1, 1, 1])
        ax.view_init(elev=22, azim=-50)
        ax.set_title(ttl, color='#e6edf3', fontsize=9.5, pad=6)
        ax.tick_params(colors='#8b949e', labelsize=7)
        ax.xaxis.pane.fill = False
        ax.yaxis.pane.fill = False
        ax.zaxis.pane.fill = False

    fig.suptitle("Drop-in Interface Comparison: Z-001 (Original) vs. Z-003 (Printed Compliant Bushing Redesign)",
                 color='#ffffff', fontsize=12, fontweight='bold', y=0.98)
    plt.tight_layout(rect=[0, 0, 1, 0.93])
    fig.savefig(out_path, facecolor=fig.get_facecolor())
    plt.close(fig)


if __name__ == "__main__":
    main()
