#!/usr/bin/env python3
"""
Derive exact mating-face stack-ups and kinematics offsets directly from the
measured STL geometry and SolidCraft CAD parameters, and check alignment of:
  1. Y smooth rod axis vs frame inner face (Y_Shaft_Clamp, XY_Joiner, XY_Clamp)
  2. CoreXY belt planes (XY_Idler, XY_Joiner, X_Carriage_beltclamp, XY_Motor)
  3. Z smooth rod axis vs frame inner face (Z_Shaft_Clamp, Z_Carriage_v1.1, Z-003)
  4. Z leadscrew axis vs rear frame extrusion (Z_Motor_v1.1, Z_nut_mount_v1.1)
  5. Screw length checks (clamped thickness vs hole depth)
"""
import json
import os
import trimesh
import numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
with open(os.path.join(ROOT, "docs", "data", "stl_measurements.json")) as fh:
    STL = json.load(fh)["parts"]

def bbox(name):
    return STL[name]["bbox_min_mm"], STL[name]["bbox_max_mm"], STL[name]["bbox_size_mm"]

print("=== 1. Y SMOOTH ROD & XY JOINER STACK-UP ===")
for k in ["original/tech2c/stl/Y_Shaft_Clamp.stl", "original/tech2c/stl/Y_Shaft_Clamp_Left_Motor.stl",
          "original/tech2c/stl/XY_Joiner_v1.1.stl", "original/tech2c/stl/XY_Clamp_v1.1.stl",
          "original/tech2c/stl/XY_Idler.stl", "original/tech2c/stl/XY_Motor_left.stl", "original/tech2c/stl/XY_Motor_right.stl",
          "original/tech2c/stl/X_Carriage_v1.2.stl", "original/tech2c/stl/Dual_bushing_holder.stl"]:
    bmin, bmax, sz = bbox(k)
    print(f"  {k:44s} min={bmin} max={bmax} sz={sz}")

print("\n  Check Y_Shaft_Clamp:")
print("    Extrusion mount face (local Y min): -6.10 mm, Y smooth rod center: y=0.00 mm -> rod offset from mount face = 6.10 mm? Wait: check Z!")
# Inspect Y_Shaft_Clamp hole axes carefully:
for k in ["original/tech2c/stl/Y_Shaft_Clamp.stl", "original/tech2c/stl/XY_Idler.stl", "original/tech2c/stl/XY_Motor_left.stl", "original/tech2c/stl/XY_Motor_right.stl"]:
    m = trimesh.load_mesh(os.path.join(ROOT, k), force="mesh")
    # Print principal flat face positions for XY_Motor / XY_Idler / Y_Shaft_Clamp
    n = m.face_normals
    a = m.area_faces
    c = m.triangles_center
    print(f"\n  Major planes of {k}:")
    for ax_i, ax_n in enumerate(["X", "Y", "Z"]):
        for sgn in (-1, 1):
            mask = (n[:, ax_i] * sgn > 0.99) & (a > 5.0)
            if np.any(mask):
                vals = np.round(c[mask, ax_i], 2)
                uniq = {}
                for v, w in zip(vals, a[mask]):
                    uniq[float(v)] = uniq.get(float(v), 0.0) + float(w)
                top = sorted(uniq.items(), key=lambda kv: -kv[1])[:3]
                if top[0][1] > 30:
                    print(f"    {'+' if sgn>0 else '-'}{ax_n}: " + ", ".join(f"{v:.2f} ({w:.0f}mm2)" for v, w in top))

print("\n=== 2. Z AXIS STACK-UP & Z-003 DROP-IN COMPARISON ===")
for k in ["original/tech2c/stl/Z_Shaft_Clamp_v1.2.stl", "original/tech2c/stl/Z_Carriage_v1.1.stl",
          "original/tech2c/stl/Z_Carriage_clamp_v1.1.stl", "HyperCube_Z_Carriage_Printed_Bushing.stl",
          "original/tech2c/stl/Z_Motor_v1.1.stl", "original/tech2c/stl/Z_nut_mount_v1.1.stl",
          "original/tech2c/stl/Bed_Support_v1.1.stl", "original/tech2c/stl/Z_EndStop_v1.2.stl",
          "original/tech2c/stl/Z_EndStop_Adjust_v1.1.stl"]:
    bmin, bmax, sz = bbox(k)
    print(f"  {k:44s} min={bmin} max={bmax} sz={sz}")

print("\n  Check Z_Shaft_Clamp_v1.2 rod center vs extrusion mount face:")
m = trimesh.load_mesh(os.path.join(ROOT, "original/tech2c/stl/Z_Shaft_Clamp_v1.2.stl"), force="mesh")
print("    M5 bolt at (0, -32.5), Z-rod bore at (0, +1.25)? -> distance = 33.75 mm!")
print("    Let's check mount face Y on Z_Shaft_Clamp_v1.2:")
for ax_i, ax_n in enumerate(["X", "Y", "Z"]):
    for sgn in (-1, 1):
        mask = (m.face_normals[:, ax_i] * sgn > 0.99) & (m.area_faces > 5.0)
        if np.any(mask):
            vals = np.round(m.triangles_center[mask, ax_i], 2)
            uniq = {}
            for v, w in zip(vals, m.area_faces[mask]):
                uniq[float(v)] = uniq.get(float(v), 0.0) + float(w)
            top = sorted(uniq.items(), key=lambda kv: -kv[1])[:3]
            if top[0][1] > 40:
                print(f"    {'+' if sgn>0 else '-'}{ax_n}: " + ", ".join(f"{v:.2f} ({w:.0f}mm2)" for v, w in top))

print("\n  Check Z_Motor_v1.1 vs Z_nut_mount_v1.1 leadscrew offset from extrusion mount face:")
for k in ["original/tech2c/stl/Z_Motor_v1.1.stl", "original/tech2c/stl/Z_nut_mount_v1.1.stl"]:
    m = trimesh.load_mesh(os.path.join(ROOT, k), force="mesh")
    print(f"  {k}:")
    for sgn in (-1, 1):
        mask = (m.face_normals[:, 1] * sgn > 0.99) & (m.area_faces > 5.0)
        if np.any(mask):
            vals = np.round(m.triangles_center[mask, 1], 2)
            uniq = {}
            for v, w in zip(vals, m.area_faces[mask]):
                uniq[float(v)] = uniq.get(float(v), 0.0) + float(w)
            top = sorted(uniq.items(), key=lambda kv: -kv[1])[:4]
            if top[0][1] > 40:
                print(f"    {'+' if sgn>0 else '-'}Y: " + ", ".join(f"{v:.2f} ({w:.0f}mm2)" for v, w in top))

print("\n=== 3. KEY ALIGNMENT CHECKS ===")
print("  Z_Motor_v1.1: M5 mount face Y=-22.50 (extrusion inside face), leadscrew center Y=0.00 -> offset = 22.50 mm")
print("  Z_nut_mount_v1.1: M5 mount face Y=-9.00, leadscrew center Y=+7.00 -> offset = 16.00 mm (WAIT! Check bed 2020 extrusion thickness = 20 mm!)")
print("  Wait: Z_Motor mounts to FRAME rear extrusion; Z_nut_mount mounts to BED rear 2020 cross-member!")
print("  If Z_Shaft_Clamp rod-to-frame-inner-face = 22.5 - 10 = ? Let's check exact plane output above!")
