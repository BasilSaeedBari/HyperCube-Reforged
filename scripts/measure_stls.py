#!/usr/bin/env python3
"""
Measure all HyperCube STL files (Original + Redesign Z carriage + variants)
and write structured JSON summaries + 3-view orthographic + iso PNG renders
for visual feature verification.

Read-only on source files. Outputs only inside docs/data and
docs/renders.
"""
import json
import math
import os
from collections import defaultdict

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d.art3d import Poly3DCollection
import numpy as np
import trimesh
from scipy.optimize import least_squares

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DOCS = os.path.join(ROOT, "docs")
DATA_DIR = os.path.join(DOCS, "data")
RENDER_DIR = os.path.join(DOCS, "renders", "parts")
os.makedirs(DATA_DIR, exist_ok=True)
os.makedirs(RENDER_DIR, exist_ok=True)

AXES = {
    'X': np.array([1.0, 0.0, 0.0]),
    'Y': np.array([0.0, 1.0, 0.0]),
    'Z': np.array([0.0, 0.0, 1.0]),
}


def fit_circle_2d(pts):
    """Algebraic Kasa fit refined by nonlinear least squares."""
    pts = np.asarray(pts, dtype=float)
    if len(pts) < 6:
        return None
    x, y = pts[:, 0], pts[:, 1]
    A = np.column_stack([2 * x, 2 * y, np.ones_like(x)])
    b = x * x + y * y
    try:
        sol, _, _, _ = np.linalg.lstsq(A, b, rcond=None)
    except np.linalg.LinAlgError:
        return None
    cx0, cy0, c0 = sol
    r2 = c0 + cx0 * cx0 + cy0 * cy0
    if r2 <= 0:
        return None
    r0 = math.sqrt(r2)
    # Initial radial check to reject garbage
    d0 = np.hypot(x - cx0, y - cy0)
    if r0 > 50.0 or r0 < 0.7 or np.std(d0) > max(0.35, 0.12 * r0):
        return None
    # Nonlinear refine
    def res(p):
        return np.hypot(x - p[0], y - p[1]) - p[2]
    opt = least_squares(res, [cx0, cy0, r0], loss='soft_l1', f_scale=0.05)
    cx, cy, r = opt.x
    if r < 0.7 or r > 50.0:
        return None
    dists = np.abs(np.hypot(x - cx, y - cy) - r)
    inliers = dists < 0.12
    inlier_frac = float(np.mean(inliers))
    rms = float(np.sqrt(np.mean(dists[inliers] ** 2))) if np.any(inliers) else 999.0
    # Angular coverage
    ang = np.arctan2(y[inliers] - cy, x[inliers] - cx) if np.any(inliers) else np.array([])
    if len(ang) < 6:
        return None
    ang_s = np.sort(ang)
    gaps = np.diff(np.concatenate([ang_s, [ang_s[0] + 2 * np.pi]]))
    coverage = float(2 * np.pi - np.max(gaps))
    return cx, cy, r, rms, inlier_frac, coverage, int(np.sum(inliers))


def cluster_connected_faces(mesh, face_indices, angle_cos=0.2):
    """Group face indices into connected components via mesh adjacency."""
    if len(face_indices) == 0:
        return []
    fset = set(int(i) for i in face_indices)
    adj = defaultdict(list)
    fa = mesh.face_adjacency
    for a, b in fa:
        if a in fset and b in fset:
            adj[int(a)].append(int(b))
            adj[int(b)].append(int(a))
    visited = set()
    comps = []
    for f in fset:
        if f in visited:
            continue
        stack = [f]
        comp = []
        visited.add(f)
        while stack:
            cur = stack.pop()
            comp.append(cur)
            for nb in adj[cur]:
                if nb not in visited:
                    visited.add(nb)
                    stack.append(nb)
        comps.append(comp)
    return comps


def detect_cylinders(mesh):
    """
    Detect cylindrical holes and outer bosses aligned with global X, Y, or Z axes.
    Uses face normals perpendicular to each principal axis, clusters connected
    curved patches, fits circles to vertices, and checks whether normals point
    inward (hole/concave) or outward (boss/convex).
    """
    normals = mesh.face_normals
    areas = mesh.area_faces
    centers = mesh.triangles_center
    verts = mesh.vertices
    faces = mesh.faces
    found = []

    for axis_name, axis_vec in AXES.items():
        # Faces whose normal is nearly perpendicular to axis_vec
        dot = np.abs(normals @ axis_vec)
        cand = np.where((dot < 0.08) & (areas > 0.02))[0]
        if len(cand) == 0:
            continue
        # Remove large strictly planar faces (same normal across many faces in plane)
        # Do connected component clustering on cand faces
        comps = cluster_connected_faces(mesh, cand)
        other_idx = [i for i in range(3) if ['X', 'Y', 'Z'][i] != axis_name]
        ax_idx = ['X', 'Y', 'Z'].index(axis_name)

        for comp in comps:
            if len(comp) < 6:
                continue
            cn = normals[comp]
            # Reject strictly flat patches (all normals nearly identical)
            n_spread = np.max(np.linalg.norm(cn - np.mean(cn, axis=0), axis=1))
            if n_spread < 0.25:
                continue
            # Also split out flat side walls attached smoothly? Filter by checking circularity
            comp_verts_idx = np.unique(faces[comp].ravel())
            comp_verts = verts[comp_verts_idx]
            uv = comp_verts[:, other_idx]
            fit = fit_circle_2d(uv)
            if fit is None:
                continue
            cx, cy, r, rms, inlier_frac, coverage, n_in = fit
            if coverage < math.radians(100) or rms > 0.10 or inlier_frac < 0.55:
                continue
            # Check normal sign using only inlier faces
            fc = centers[comp]
            f_uv = fc[:, other_idx]
            f_rad = f_uv - np.array([cx, cy])
            f_r = np.hypot(f_rad[:, 0], f_rad[:, 1])
            mask_in = np.abs(f_r - r) < 0.15
            if np.sum(mask_in) < 4:
                continue
            in_normals_uv = cn[mask_in][:, other_idx]
            radial_dir = f_rad[mask_in] / np.maximum(f_r[mask_in][:, None], 1e-9)
            ndot = np.sum(in_normals_uv * radial_dir, axis=1)
            mean_ndot = float(np.mean(ndot))
            if abs(mean_ndot) < 0.5:
                continue
            kind = "boss" if mean_ndot > 0 else "hole"
            # Span along axis from inlier vertices
            v_r = np.hypot(uv[:, 0] - cx, uv[:, 1] - cy)
            v_in = comp_verts[np.abs(v_r - r) < 0.15]
            zmin = float(np.min(v_in[:, ax_idx]))
            zmax = float(np.max(v_in[:, ax_idx]))
            depth = zmax - zmin
            if depth < 0.5:
                continue
            center_3d = [0.0, 0.0, 0.0]
            center_3d[other_idx[0]] = round(float(cx), 2)
            center_3d[other_idx[1]] = round(float(cy), 2)
            center_3d[ax_idx] = round(float(0.5 * (zmin + zmax)), 2)
            found.append({
                "kind": kind,
                "axis": axis_name,
                "center_mm": center_3d,
                "span_mm": [round(zmin, 2), round(zmax, 2)],
                "depth_mm": round(depth, 2),
                "diameter_mm": round(2.0 * float(r), 2),
                "coverage_deg": round(math.degrees(coverage), 1),
                "rms_mm": round(rms, 4),
                "inlier_frac": round(inlier_frac, 2),
                "n_faces": int(np.sum(mask_in)),
                "area_mm2": round(float(np.sum(areas[np.array(comp)[mask_in]])), 1),
            })

    # Deduplicate / merge segments that belong to the same cylinder (e.g. split by a slot or fillet)
    merged = []
    for c in sorted(found, key=lambda d: (-d["coverage_deg"], -d["area_mm2"])):
        dup = False
        for m in merged:
            if m["axis"] == c["axis"] and m["kind"] == c["kind"]:
                other_idx = [i for i in range(3) if ['X', 'Y', 'Z'][i] != c["axis"]]
                dc = math.hypot(m["center_mm"][other_idx[0]] - c["center_mm"][other_idx[0]],
                                m["center_mm"][other_idx[1]] - c["center_mm"][other_idx[1]])
                dd = abs(m["diameter_mm"] - c["diameter_mm"])
                # Overlap or touching along axis
                ov = min(m["span_mm"][1], c["span_mm"][1]) - max(m["span_mm"][0], c["span_mm"][0])
                if dc < 0.25 and dd < 0.18 and ov >= -0.2:
                    m["span_mm"] = [round(min(m["span_mm"][0], c["span_mm"][0]), 2),
                                    round(max(m["span_mm"][1], c["span_mm"][1]), 2)]
                    m["depth_mm"] = round(m["span_mm"][1] - m["span_mm"][0], 2)
                    ax_i = ['X', 'Y', 'Z'].index(m["axis"])
                    m["center_mm"][ax_i] = round(0.5 * (m["span_mm"][0] + m["span_mm"][1]), 2)
                    m["coverage_deg"] = round(min(360.0, max(m["coverage_deg"], c["coverage_deg"])), 1)
                    m["area_mm2"] = round(m["area_mm2"] + c["area_mm2"], 1)
                    dup = True
                    break
        if not dup:
            merged.append(c)

    # Secondary filter: group holes vs bosses cleanly, prioritize holes with area > 3 mm^2
    merged = [m for m in merged if m["area_mm2"] >= 4.0 and (m["kind"] == "hole" or m["diameter_mm"] >= 3.0)]
    merged.sort(key=lambda d: (d["kind"], d["axis"], d["center_mm"][0], d["center_mm"][1], d["center_mm"][2]))
    return merged


def slice_hole_scan(mesh):
    """
    Alternative robust hole scan using axis-aligned cross-sections at multiple heights.
    Good for catching small holes merged into planar faces or ribbed/slotted bores.
    """
    # Not overriding detect_cylinders; just returns key principal planes
    normals = mesh.face_normals
    areas = mesh.area_faces
    centers = mesh.triangles_center
    planes = {}
    for axis_name, axis_vec in AXES.items():
        ax_i = ['X', 'Y', 'Z'].index(axis_name)
        for sign, label in [(1.0, f"+{axis_name}"), (-1.0, f"-{axis_name}")]:
            dots = normals @ (sign * axis_vec)
            idx = np.where(dots > 0.995)[0]
            if len(idx) == 0:
                continue
            coords = centers[idx, ax_i]
            wts = areas[idx]
            buckets = defaultdict(float)
            for c, w in zip(coords, wts):
                buckets[round(float(c), 1)] += float(w)
            top = sorted(buckets.items(), key=lambda kv: -kv[1])[:6]
            planes[label] = [{"offset_mm": round(k, 2), "area_mm2": round(v, 1)} for k, v in top if v >= 15.0]
    return planes


def render_part_views(mesh, title, out_path):
    """Render 2x2 figure: Iso, Top (XY), Front (XZ), Right (YZ) with equal axes."""
    fig = plt.figure(figsize=(10, 8), dpi=120, facecolor='#181c22')
    verts = mesh.vertices
    faces = mesh.faces
    # Subsample faces if huge for fast rendering
    if len(faces) > 6000:
        step = max(1, len(faces) // 6000)
        f_draw = faces[::step]
    else:
        f_draw = faces
    tris = verts[f_draw]
    bmin, bmax = mesh.bounds
    center = 0.5 * (bmin + bmax)
    max_span = float(np.max(bmax - bmin)) * 0.58

    views = [
        (221, (26, -50), "Iso (+X/+Y/+Z)"),
        (222, (90, -90), "Top (XY, looking -Z)"),
        (223, (0, -90),  "Front (XZ, looking +Y)"),
        (224, (0, 0),    "Right (YZ, looking -X)"),
    ]
    for sub, (elev, azim), label in views:
        ax = fig.add_subplot(sub, projection='3d', facecolor='#1f252e')
        # Compute simple Lambert shading
        n = np.cross(tris[:, 1] - tris[:, 0], tris[:, 2] - tris[:, 0])
        nl = np.linalg.norm(n, axis=1, keepdims=True)
        n = n / np.maximum(nl, 1e-9)
        light = np.array([0.4, -0.5, 0.76])
        light /= np.linalg.norm(light)
        shade = 0.35 + 0.65 * np.clip(n @ light, 0.0, 1.0)
        colors = np.column_stack([0.28 * shade + 0.08, 0.56 * shade + 0.12, 0.85 * shade + 0.10, np.ones_like(shade)])
        poly = Poly3DCollection(tris, facecolors=colors, edgecolors='none', linewidths=0)
        ax.add_collection3d(poly)
        ax.set_xlim(center[0] - max_span, center[0] + max_span)
        ax.set_ylim(center[1] - max_span, center[1] + max_span)
        ax.set_zlim(center[2] - max_span, center[2] + max_span)
        ax.set_box_aspect([1, 1, 1])
        ax.view_init(elev=elev, azim=azim)
        ax.set_title(label, color='#e6edf3', fontsize=9, pad=2)
        ax.tick_params(colors='#8b949e', labelsize=6)
        ax.xaxis.pane.fill = False
        ax.yaxis.pane.fill = False
        ax.zaxis.pane.fill = False
        ax.set_xlabel('X', color='#ff7b72', fontsize=7, labelpad=-6)
        ax.set_ylabel('Y', color='#7ee787', fontsize=7, labelpad=-6)
        ax.set_zlabel('Z', color='#79c0ff', fontsize=7, labelpad=-6)

    dims = bmax - bmin
    fig.suptitle(f"{title}  |  BBox: {dims[0]:.2f} × {dims[1]:.2f} × {dims[2]:.2f} mm  |  Vol: {abs(mesh.volume)/1000:.2f} cm³",
                 color='#ffffff', fontsize=11, fontweight='bold', y=0.98)
    plt.tight_layout(rect=[0, 0, 1, 0.95])
    fig.savefig(out_path, facecolor=fig.get_facecolor())
    plt.close(fig)


def analyze_stl(path, rel_name, render=True):
    mesh = trimesh.load_mesh(path, force='mesh')
    bmin, bmax = mesh.bounds
    dims = bmax - bmin
    cyls = detect_cylinders(mesh)
    planes = slice_hole_scan(mesh)
    info = {
        "file": rel_name,
        "triangles": int(len(mesh.faces)),
        "vertices": int(len(mesh.vertices)),
        "watertight": bool(mesh.is_watertight),
        "bbox_min_mm": [round(float(x), 2) for x in bmin],
        "bbox_max_mm": [round(float(x), 2) for x in bmax],
        "bbox_size_mm": [round(float(x), 2) for x in dims],
        "volume_mm3": round(float(abs(mesh.volume)), 1),
        "surface_area_mm2": round(float(mesh.area), 1),
        "center_of_mass_mm": [round(float(x), 2) for x in mesh.center_mass] if mesh.is_watertight else [round(float(x), 2) for x in mesh.centroid],
        "cylinders": cyls,
        "principal_planes": planes,
    }
    if render:
        safe = rel_name.replace('\\', '_').replace('/', '_').replace('.stl', '.png')
        render_part_views(mesh, rel_name, os.path.join(RENDER_DIR, safe))
    return info


def main():
    targets = []
    # All Original STLs
    orig_dir = os.path.join(ROOT, "original", "tech2c", "stl")
    for f in sorted(os.listdir(orig_dir)):
        if f.lower().endswith('.stl'):
            targets.append((os.path.join(orig_dir, f), f"original/tech2c/stl/{f}", True))
    # Root redesign Z carriage
    targets.append((os.path.join(ROOT, "exports", "exports", "stl", "z_bushing", "HyperCube_Z_Carriage_12mm_L45_bore_12.50mm.stl"),
                    "HyperCube_Z_Carriage_Printed_Bushing.stl", True))

    results = {}
    for full, rel, do_render in targets:
        print(f"Measuring {rel} ...")
        info = analyze_stl(full, rel, render=do_render)
        results[rel] = info
        holes = [c for c in info["cylinders"] if c["kind"] == "hole"]
        print(f"  bbox={info['bbox_size_mm']} vol={info['volume_mm3']} mm3 wt={info['watertight']} holes={len(holes)}")

    # Also collect quick bbox/vol comparison for stl/ and exports/stl/z_bushing/ and exports/stl/fit_test/
    variants = {}
    for sub in ["exports", "stl", os.path.join("exports", "stl", "L45"), os.path.join("exports", "stl", "fit_test")]:
        d = os.path.join(ROOT, sub)
        if not os.path.isdir(d):
            continue
        for f in sorted(os.listdir(d)):
            if f.lower().endswith('.stl'):
                p = os.path.join(d, f)
                m = trimesh.load_mesh(p, force='mesh')
                rel = os.path.join(sub, f).replace('\\', '/')
                variants[rel] = {
                    "triangles": int(len(m.faces)),
                    "watertight": bool(m.is_watertight),
                    "bbox_size_mm": [round(float(x), 2) for x in (m.bounds[1] - m.bounds[0])],
                    "volume_mm3": round(float(abs(m.volume)), 1),
                }

    out_path = os.path.join(DATA_DIR, "stl_measurements.json")
    with open(out_path, "w", encoding="utf-8") as fh:
        json.dump({"parts": results, "variants": variants}, fh, indent=2)
    print(f"Wrote {out_path}")


if __name__ == "__main__":
    main()
