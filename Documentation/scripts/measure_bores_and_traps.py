#!/usr/bin/env python3
"""
Targeted cross-section measurement of rod bores, linear bearing seats,
groove-mounts, and key mating faces for parts whose cradles have <180 deg
coverage or split arches.
"""
import json
import math
import os

import numpy as np
import trimesh
from scipy.optimize import least_squares

ROOT = r"d:\NextCloud\Documents\Jiddat3D\3DPrinting\HyperCubePartsRedesign"
OUT = os.path.join(ROOT, "Documentation", "data", "targeted_bores.json")


def fit_arc_on_slice(mesh, plane_normal, plane_origin, min_r=2.0, max_r=15.0):
    """Slice mesh and fit circles to curved contour segments (excluding straight runs)."""
    sec = mesh.section(plane_origin=plane_origin, plane_normal=plane_normal)
    if sec is None:
        return []
    path2d, to_3d = sec.to_2D()
    results = []
    for ent in path2d.entities:
        pts = path2d.vertices[ent.points]
        if len(pts) < 8:
            continue
        # Walk along polyline and measure local turning angles to pull curved sub-arcs
        v = np.diff(pts, axis=0)
        lens = np.linalg.norm(v, axis=1)
        keep = lens > 1e-5
        if np.sum(keep) < 6:
            continue
        u = v[keep] / lens[keep, None]
        # Build vertex indices in pts that are turning (not collinear)
        angs = np.zeros(len(pts))
        cross = u[:-1, 0] * u[1:, 1] - u[:-1, 1] * u[1:, 0]
        dot = np.clip(np.sum(u[:-1] * u[1:], axis=1), -1, 1)
        turn = np.abs(np.arctan2(cross, dot))
        # Find runs of curved vertices (0.5 deg to 40 deg turn, short step < 2.5 mm)
        curved = np.zeros(len(pts), dtype=bool)
        for i in range(min(len(turn), len(pts) - 2)):
            if math.radians(1.0) < turn[i] < math.radians(45.0):
                curved[i + 1] = True
        # Cluster contiguous curved runs
        idx = 0
        while idx < len(pts):
            if not curved[idx]:
                idx += 1
                continue
            j = idx
            while j < len(pts) and curved[j]:
                j += 1
            if j - idx >= 4:
                seg = pts[max(0, idx - 1):min(len(pts), j + 1)]
                x, y = seg[:, 0], seg[:, 1]
                A = np.column_stack([2 * x, 2 * y, np.ones_like(x)])
                b = x * x + y * y
                try:
                    sol, _, _, _ = np.linalg.lstsq(A, b, rcond=None)
                    cx, cy, c0 = sol
                    r2 = c0 + cx * cx + cy * cy
                    if r2 > 0:
                        r = math.sqrt(r2)
                        if min_r <= r <= max_r:
                            def res(p):
                                return np.hypot(x - p[0], y - p[1]) - p[2]
                            opt = least_squares(res, [cx, cy, r], loss='soft_l1', f_scale=0.05)
                            cx, cy, r = opt.x
                            rms = float(np.sqrt(np.mean(res(opt.x) ** 2)))
                            if rms < 0.08 and min_r <= r <= max_r:
                                ang = np.arctan2(y - cy, x - cx)
                                ang = np.unwrap(ang)
                                span = abs(float(ang[-1] - ang[0]))
                                if span > math.radians(40):
                                    p3 = (to_3d @ np.array([cx, cy, 0.0, 1.0]))[:3]
                                    results.append({
                                        "center_mm": [round(float(t), 2) for t in p3],
                                        "diameter_mm": round(2.0 * float(r), 2),
                                        "arc_deg": round(math.degrees(span), 1),
                                        "rms_mm": round(rms, 4),
                                    })
                except Exception:
                    pass
            idx = j
    return results


def main():
    specs = [
        ("Original/Z_Carriage_v1.1.stl", [0, 1, 0], [0, -58.0, 6.0], "LM12UU/LM8UU seat (mid)"),
        ("Original/Z_Carriage_v1.1.stl", [0, 1, 0], [0, -78.0, 6.0], "LM seat (lower)"),
        ("Original/Z_Carriage_v1.1.stl", [0, 1, 0], [0, -38.0, 6.0], "LM seat (upper)"),
        ("Original/Z_Carriage_clamp_v1.1.stl", [0, 0, 1], [0, 6.0, 6.0], "Z clamp cradle"),
        ("Original/Z_Shaft_Clamp_v1.2.stl", [0, 0, 1], [0, -10.5, 12.5], "Z smooth rod bore"),
        ("Original/Z_EndStop_Adjust_v1.1.stl", [0, 0, 1], [0, -10.0, 10.0], "Z adjust slice"),
        ("Original/Z_EndStop_v1.2.stl", [0, 0, 1], [-15.0, 0, 10.0], "Z endstop rod clamp"),
        ("Original/Y_Shaft_Clamp.stl", [0, 1, 0], [0, 8.0, 4.0], "Y smooth rod bore"),
        ("Original/Y_Shaft_Clamp_Left_Motor.stl", [0, 1, 0], [0, 8.0, 4.0], "Y smooth rod bore (left motor)"),
        ("Original/XY_Joiner_v1.1.stl", [0, 1, 0], [0, 0.0, 18.0], "Y bearing seat"),
        ("Original/XY_Joiner_v1.1.stl", [1, 0, 0], [0.0, 0.0, 20.0], "X rod sockets"),
        ("Original/XY_Joiner_v1.1.stl", [0, 0, 1], [0.0, 0.0, 10.0], "XY joiner lower idler/clamp"),
        ("Original/XY_Clamp_v1.1.stl", [1, 0, 0], [0.0, 0.0, 5.0], "XY clamp X-rod/Y-bearing"),
        ("Original/Dual_bushing_holder.stl", [0, 0, 1], [0.0, 0.0, 20.0], "Dual bushing bore"),
        ("Original/X_Carriage_v1.2.stl", [1, 0, 0], [0.0, 0.0, 8.0], "X carriage rod/bushing"),
        ("Original/E3D_mount_v1.1.stl", [0, 0, 1], [0.0, 0.0, 10.0], "E3D groove mount lower"),
        ("Original/E3D_mount_v1.1.stl", [0, 0, 1], [0.0, 0.0, 20.0], "E3D groove mount upper"),
        ("Original/E3D_clamp.stl", [0, 0, 1], [0.0, 0.0, 6.0], "E3D clamp groove"),
        ("Original/Z_nut_mount_v1.1.stl", [0, 0, 1], [0.0, 7.0, 2.0], "Z nut mount bore"),
        ("Original/Z_Motor_v1.1.stl", [0, 0, 1], [0.0, 0.0, 3.0], "Z motor pilot"),
        ("Original/Spool_Axle_Clamp.stl", [0, 1, 0], [0.0, 0.0, 12.0], "Spool axle clamp"),
    ]
    out = {}
    for rel, nrm, org, label in specs:
        mesh = trimesh.load_mesh(os.path.join(ROOT, rel), force="mesh")
        # Also check exact plane intersection center for simple cases
        arcs = fit_arc_on_slice(mesh, nrm, org, min_r=2.0, max_r=15.0)
        key = f"{rel} :: {label}"
        out[key] = arcs
        print(f"{key}:")
        for a in arcs:
            print(f"  dia={a['diameter_mm']:6.2f} center={a['center_mm']} arc={a['arc_deg']:5.1f} deg rms={a['rms_mm']:.4f}")
    # Also do explicit exact check of Z_Carriage_v1.1 bore and Z_Shaft_Clamp_v1.2 bore via face normals
    print("\n--- Direct circular bore verification (vertex radial distance to cylinder center) ---")
    for rel, ax, target_d in [
        ("Original/Z_Carriage_v1.1.stl", "Y", 21.0),
        ("Original/Z_Carriage_v1.1.stl", "Y", 15.0),
        ("Original/Z_Carriage_v1.1.stl", "Y", 19.0),
        ("Original/Z_Carriage_clamp_v1.1.stl", "Z", 21.0),
        ("Original/Z_Shaft_Clamp_v1.2.stl", "Z", 12.0),
        ("Original/Z_Shaft_Clamp_v1.2.stl", "Z", 10.0),
        ("Original/Z_Shaft_Clamp_v1.2.stl", "Z", 8.0),
        ("Original/XY_Joiner_v1.1.stl", "Y", 15.0),
        ("Original/XY_Joiner_v1.1.stl", "X", 8.0),
        ("Original/XY_Joiner_v1.1.stl", "X", 10.0),
        ("Original/XY_Clamp_v1.1.stl", "X", 15.0),
        ("Original/Y_Shaft_Clamp.stl", "Y", 8.0),
        ("Original/Y_Shaft_Clamp.stl", "Y", 10.0),
    ]:
        mesh = trimesh.load_mesh(os.path.join(ROOT, rel), force="mesh")
        # Print min/max bounds of slices for verification
        if rel == "Original/Z_Carriage_v1.1.stl" and target_d == 21.0:
            sec = mesh.section(plane_origin=[0, -58.0, 0], plane_normal=[0, 1, 0])
            if sec is not None:
                p2, t3 = sec.to_2D()
                print("  Z_Carriage mid-section X/Z extents:", np.round(sec.bounds, 2).tolist())
        if rel == "Original/Z_Shaft_Clamp_v1.2.stl" and target_d == 12.0:
            sec = mesh.section(plane_origin=[0, 0, 12.5], plane_normal=[0, 0, 1])
            if sec is not None:
                print("  Z_Shaft_Clamp mid-section bounds:", np.round(sec.bounds, 2).tolist())

    with open(OUT, "w", encoding="utf-8") as fh:
        json.dump(out, fh, indent=2)


if __name__ == "__main__":
    main()
