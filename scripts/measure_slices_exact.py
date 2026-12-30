#!/usr/bin/env python3
"""
Exact 2D cross-section measurement using face-vertex normal filtering (robust
against 2-point Line entities in trimesh) and PNG contact sheets for visual
verification of every STL part's orientation and features.
"""
import json
import math
import os

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
import trimesh
from PIL import Image, ImageDraw, ImageFont
from scipy.optimize import least_squares

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RDIR = os.path.join(ROOT, "docs", "renders", "parts")
OUT_JSON = os.path.join(ROOT, "docs", "data", "exact_features.json")


def measure_part_cyls_relaxed(mesh):
    """
    Detect cylinders with >= 70 deg angular coverage (catches half-round bearing
    cradles, split rod clamps, E3D groove mounts, and chamfered holes).
    Uses normal-to-axis dot product + vertex radius histogram around symmetry centers.
    """
    normals = mesh.face_normals
    areas = mesh.area_faces
    centers = mesh.triangles_center
    verts = mesh.vertices
    faces = mesh.faces
    found = []

    axes = [('X', 0, np.array([1.0, 0, 0])), ('Y', 1, np.array([0, 1.0, 0])), ('Z', 2, np.array([0, 0, 1.0]))]
    for ax_name, ax_i, ax_v in axes:
        other = [i for i in range(3) if i != ax_i]
        # Candidate curved faces perpendicular to axis
        dot = np.abs(normals @ ax_v)
        cand = np.where((dot < 0.08) & (areas > 0.02))[0]
        if len(cand) < 4:
            continue
        # Reject pure axis-aligned flat faces (|n_x|>0.99 or |n_y|>0.99 or |n_z|>0.99)
        axis_flat = np.max(np.abs(normals[cand]), axis=1) > 0.992
        curved = cand[~axis_flat]
        if len(curved) < 4:
            continue
        # Estimate circle center per pair? Even cleaner: connected components of curved faces
        from collections import defaultdict
        fset = set(int(i) for i in curved)
        adj = defaultdict(list)
        for a, b in mesh.face_adjacency:
            if a in fset and b in fset:
                adj[int(a)].append(int(b))
                adj[int(b)].append(int(a))
        visited = set()
        for f0 in fset:
            if f0 in visited:
                continue
            comp = []
            st = [f0]
            visited.add(f0)
            while st:
                cur = st.pop()
                comp.append(cur)
                for nb in adj[cur]:
                    if nb not in visited:
                        visited.add(nb)
                        st.append(nb)
            if len(comp) < 4:
                continue
            cn = normals[comp]
            if np.max(np.linalg.norm(cn - np.mean(cn, axis=0), axis=1)) < 0.2:
                continue
            vidx = np.unique(faces[comp].ravel())
            cv = verts[vidx]
            uv = cv[:, other]
            if len(uv) < 6:
                continue
            x, y = uv[:, 0], uv[:, 1]
            A = np.column_stack([2 * x, 2 * y, np.ones_like(x)])
            b = x * x + y * y
            try:
                sol, _, _, _ = np.linalg.lstsq(A, b, rcond=None)
            except Exception:
                continue
            cx, cy, c0 = sol
            r2 = c0 + cx * cx + cy * cy
            if r2 <= 0:
                continue
            r0 = math.sqrt(r2)
            if r0 < 1.0 or r0 > 30.0:
                continue
            def res(p):
                return np.hypot(x - p[0], y - p[1]) - p[2]
            opt = least_squares(res, [cx, cy, r0], loss='soft_l1', f_scale=0.05)
            cx, cy, r = opt.x
            if r < 1.0 or r > 30.0:
                continue
            d = np.abs(np.hypot(x - cx, y - cy) - r)
            inl = d < 0.12
            if np.sum(inl) < 5 or np.mean(inl) < 0.6:
                continue
            rms = float(np.sqrt(np.mean(d[inl] ** 2)))
            if rms > 0.08:
                continue
            ang = np.sort(np.arctan2(y[inl] - cy, x[inl] - cx))
            gaps = np.diff(np.concatenate([ang, [ang[0] + 2 * np.pi]]))
            cov = float(2 * np.pi - np.max(gaps))
            if cov < math.radians(65):
                continue
            # Normal direction (hole vs boss)
            fc = centers[comp]
            fuv = fc[:, other] - np.array([cx, cy])
            fr = np.hypot(fuv[:, 0], fuv[:, 1])
            fin = np.abs(fr - r) < 0.15
            if np.sum(fin) < 3:
                continue
            rdir = fuv[fin] / np.maximum(fr[fin][:, None], 1e-9)
            md = float(np.mean(np.sum(cn[fin][:, other] * rdir, axis=1)))
            if abs(md) < 0.5:
                continue
            kind = "boss" if md > 0 else "hole"
            span_v = cv[inl][:, ax_i]
            smin, smax = float(np.min(span_v)), float(np.max(span_v))
            c3 = [0.0, 0.0, 0.0]
            c3[other[0]] = round(float(cx), 2)
            c3[other[1]] = round(float(cy), 2)
            c3[ax_i] = round(0.5 * (smin + smax), 2)
            found.append({
                "kind": kind,
                "axis": ax_name,
                "diameter_mm": round(2.0 * float(r), 2),
                "center_mm": c3,
                "span_mm": [round(smin, 2), round(smax, 2)],
                "depth_mm": round(smax - smin, 2),
                "coverage_deg": round(math.degrees(cov), 1),
                "rms_mm": round(rms, 4),
            })
    # Merge duplicates
    found.sort(key=lambda d: (d["kind"], d["axis"], -d["coverage_deg"], -d["depth_mm"]))
    merged = []
    for c in found:
        other = [i for i in range(3) if ['X', 'Y', 'Z'][i] != c["axis"]]
        dup = False
        for m in merged:
            if m["kind"] == c["kind"] and m["axis"] == c["axis"]:
                dc = math.hypot(m["center_mm"][other[0]] - c["center_mm"][other[0]],
                                m["center_mm"][other[1]] - c["center_mm"][other[1]])
                dd = abs(m["diameter_mm"] - c["diameter_mm"])
                ov = min(m["span_mm"][1], c["span_mm"][1]) - max(m["span_mm"][0], c["span_mm"][0])
                if dc < 0.35 and dd < 0.25 and ov >= -0.3:
                    m["span_mm"] = [round(min(m["span_mm"][0], c["span_mm"][0]), 2),
                                    round(max(m["span_mm"][1], c["span_mm"][1]), 2)]
                    m["depth_mm"] = round(m["span_mm"][1] - m["span_mm"][0], 2)
                    ai = ['X', 'Y', 'Z'].index(m["axis"])
                    m["center_mm"][ai] = round(0.5 * (m["span_mm"][0] + m["span_mm"][1]), 2)
                    m["coverage_deg"] = round(max(m["coverage_deg"], c["coverage_deg"]), 1)
                    dup = True
                    break
        if not dup:
            merged.append(c)
    return merged


def main():
    targets = [
        "original/tech2c/stl/Z_Carriage_v1.1.stl",
        "original/tech2c/stl/Z_Carriage_clamp_v1.1.stl",
        "original/tech2c/stl/Z_Shaft_Clamp_v1.2.stl",
        "original/tech2c/stl/Z_EndStop_Adjust_v1.1.stl",
        "original/tech2c/stl/Z_EndStop_v1.2.stl",
        "original/tech2c/stl/Y_Shaft_Clamp.stl",
        "original/tech2c/stl/Y_Shaft_Clamp_Left_Motor.stl",
        "original/tech2c/stl/XY_Joiner_v1.1.stl",
        "original/tech2c/stl/XY_Clamp_v1.1.stl",
        "original/tech2c/stl/Dual_bushing_holder.stl",
        "original/tech2c/stl/X_Carriage_v1.2.stl",
        "original/tech2c/stl/E3D_mount_v1.1.stl",
        "original/tech2c/stl/E3D_clamp.stl",
        "original/tech2c/stl/Z_nut_mount_v1.1.stl",
        "original/tech2c/stl/Spool_Axle_Clamp.stl",
    ]
    res = {}
    for rel in targets:
        m = trimesh.load_mesh(os.path.join(ROOT, rel), force="mesh")
        cyls = measure_part_cyls_relaxed(m)
        res[rel] = cyls
        print(f"\n=== {rel} ===")
        for c in cyls:
            if c["diameter_mm"] >= 6.0 or (c["kind"] == "hole" and c["coverage_deg"] >= 120):
                print(f"  {c['kind']:4s} ax={c['axis']} d={c['diameter_mm']:6.2f} c={c['center_mm']} span={c['span_mm']} cov={c['coverage_deg']:5.1f} rms={c['rms_mm']:.4f}")
    with open(OUT_JSON, "w", encoding="utf-8") as fh:
        json.dump(res, fh, indent=2)

    # Also build 2x2 contact sheets of rendered parts
    pngs = sorted([f for f in os.listdir(RDIR) if f.endswith(".png")])
    sheets_dir = os.path.join(ROOT, "docs", "renders", "sheets")
    for i in range(0, len(pngs), 4):
        chunk = pngs[i:i+4]
        sheet = Image.new("RGB", (2 * 600, 2 * 480), (20, 24, 30))
        for j, fn in enumerate(chunk):
            im = Image.open(os.path.join(RDIR, fn)).convert("RGB")
            im.thumbnail((596, 476))
            r, c = divmod(j, 2)
            sheet.paste(im, (c * 600 + 2, r * 480 + 2))
        sheet.save(os.path.join(sheets_dir, f"parts_sheet_{i//4 + 1}.jpg"), quality=85)
    print(f"\nCreated {(len(pngs)+3)//4} part render contact sheets.")


if __name__ == "__main__":
    main()
