#!/usr/bin/env python3
"""
Render CAD assembly views from camera angles matching the user's Images/MyOwn
photos and place them side-by-side with the real photos for visual comparison.

Outputs:
  Documentation/renders/compare_sheet_1.png  (3 pairs: XY_Motor_L, XY_Motor_R, XY_Idler)
  Documentation/renders/compare_sheet_2.png  (3 pairs: Z_Carriage_L, RAMPS/Z-rod, Hotend)
  Documentation/renders/cad_overview_as_built.png  (Iso, Top, Front, Rear, Right)
"""
import os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d.art3d import Poly3DCollection
import numpy as np
import trimesh
from PIL import Image

ROOT = r"d:\NextCloud\Documents\Jiddat3D\3DPrinting\HyperCubePartsRedesign"
GLB = os.path.join(ROOT, "Documentation", "cad", "hypercube_as_built.glb")
MYOWN = os.path.join(ROOT, "Images", "MyOwn")
OUT = os.path.join(ROOT, "Documentation", "renders")
os.makedirs(OUT, exist_ok=True)


def load_scene_meshes():
    sc = trimesh.load(GLB, force="scene")
    items = []
    for name in sc.geometry:
        g = sc.geometry[name]
        # Apply node transform if any
        col = [0.75, 0.77, 0.80, 1.0]
        if hasattr(g.visual, "face_colors") and len(g.visual.face_colors) > 0:
            col = (g.visual.face_colors[0] / 255.0).tolist()
        items.append((name, g, col))
    return items


def render_ax(ax, items, elev, azim, xlim, ylim, zlim, title):
    light = np.array([0.35, -0.55, 0.75])
    light /= np.linalg.norm(light)
    ax.set_facecolor("#141921")
    for name, g, col in items:
        # Quick bbox cull
        bmin, bmax = g.bounds
        if (bmax[0] < xlim[0] - 40 or bmin[0] > xlim[1] + 40 or
            bmax[1] < ylim[0] - 40 or bmin[1] > ylim[1] + 40 or
            bmax[2] < zlim[0] - 40 or bmin[2] > zlim[1] + 40):
            continue
        tris = g.triangles
        if len(tris) == 0:
            continue
        n = g.face_normals
        shade = 0.38 + 0.62 * np.clip(n @ light, 0.0, 1.0)
        fcols = np.column_stack([
            col[0] * shade,
            col[1] * shade,
            col[2] * shade,
            np.full_like(shade, 0.96 if "FRM-" not in name or "BRK" in name else 0.78),
        ])
        ax.add_collection3d(Poly3DCollection(tris, facecolors=fcols, edgecolors='none', linewidths=0))
    ax.set_xlim(*xlim)
    ax.set_ylim(*ylim)
    ax.set_zlim(*zlim)
    ax.set_box_aspect([xlim[1]-xlim[0], ylim[1]-ylim[0], zlim[1]-zlim[0]])
    ax.view_init(elev=elev, azim=azim)
    ax.set_title(title, color="#e6edf3", fontsize=9, fontweight="bold", pad=4)
    ax.tick_params(colors="#6e7681", labelsize=6)
    ax.xaxis.pane.fill = False
    ax.yaxis.pane.fill = False
    ax.zaxis.pane.fill = False
    ax.grid(color="#2a3240", linewidth=0.4)


def make_compare_sheet(items, specs, out_path, suptitle):
    fig = plt.figure(figsize=(14, 15), dpi=120, facecolor="#0d1117")
    for r, (photo_fn, elev, azim, xlim, ylim, zlim, label) in enumerate(specs):
        # Left: real photo
        ax_p = fig.add_subplot(len(specs), 2, 2 * r + 1, facecolor="#0d1117")
        img = Image.open(os.path.join(MYOWN, photo_fn)).convert("RGB")
        ax_p.imshow(img)
        ax_p.axis("off")
        ax_p.set_title(f"REAL: {photo_fn}", color="#ffd33d", fontsize=9, fontweight="bold", pad=4)

        # Right: matching CAD view
        ax_c = fig.add_subplot(len(specs), 2, 2 * r + 2, projection="3d", facecolor="#141921")
        render_ax(ax_c, items, elev, azim, xlim, ylim, zlim, f"CAD: {label}")
    fig.suptitle(suptitle, color="#ffffff", fontsize=12, fontweight="bold", y=0.99)
    plt.tight_layout(rect=[0, 0, 1, 0.97])
    fig.savefig(out_path, facecolor=fig.get_facecolor())
    plt.close(fig)
    print(f"Wrote {out_path}")


def main():
    items = load_scene_meshes()
    print(f"Loaded {len(items)} named CAD bodies from GLB")

    # Full colored CAD overview
    fig = plt.figure(figsize=(16, 10), dpi=120, facecolor="#0d1117")
    overview_views = [
        (231, (20, -52), "Iso Front-Left (+X right, +Y back, +Z up)"),
        (232, (20, 128), "Iso Rear-Right (PSU / Z-axis / RAMPS)"),
        (233, (90, -90), "Top (XY, looking -Z)"),
        (234, (0, -90),  "Front (XZ, looking +Y — LCD, Hotend)"),
        (235, (0, 90),   "Rear (XZ, looking -Y — Z rods, LS, PSU)"),
        (236, (0, 0),    "Right Side (YZ, looking -X)"),
    ]
    for sub, (el, az), ttl in overview_views:
        ax = fig.add_subplot(sub, projection="3d", facecolor="#141921")
        render_ax(ax, items, el, az, (-60, 410), (-50, 380), (-10, 440), ttl)
    fig.suptitle("HyperCube As-Built Parametric CAD Assembly (build123d STEP — EST outer 340×343×350 mm, butt-joint 2020, 2.75 mm bed setback)",
                 color="#ffffff", fontsize=11.5, fontweight="bold", y=0.98)
    plt.tight_layout(rect=[0, 0, 1, 0.95])
    ov_path = os.path.join(OUT, "cad_overview_as_built.png")
    fig.savefig(ov_path, facecolor=fig.get_facecolor())
    plt.close(fig)
    print(f"Wrote {ov_path}")

    # Side-by-side comparison sheet 1: XY corners
    sheet1 = [
        ("WhatsApp Image 2026-12-29 at 9.29.17 PM.jpeg", 10, -125, (-10, 170), (-10, 180), (220, 370), "Front-Left: XY_Motor_L + cap + GREEN belt"),
        ("WhatsApp Image 2026-12-29 at 9.29.20 PM.jpeg", 10, -55, (150, 360), (-20, 190), (220, 370), "Front-Right: XY_Motor_R + BLACK belt + EndStop"),
        ("WhatsApp Image 2026-12-29 at 9.29.17 PM (2).jpeg", 12, 130, (-10, 170), (210, 360), (230, 380), "Rear-Left: XY_Idler + Y_Clamp + Z_Clamp"),
    ]
    make_compare_sheet(items, sheet1, os.path.join(OUT, "compare_sheet_1.png"),
                       "Side-by-Side Comparison (1/2): Real Photos vs. Parametric As-Built CAD — XY Corners")

    # Side-by-side comparison sheet 2: Z axis, RAMPS, Hotend
    sheet2 = [
        ("WhatsApp Image 2026-12-29 at 9.29.16 PM (2).jpeg", 12, 140, (20, 190), (190, 340), (110, 320), "Left Z-Carriage (Z-001) + white block + bed 2020"),
        ("WhatsApp Image 2026-12-29 at 9.29.16 PM (1).jpeg", 10, 165, (-60, 180), (210, 360), (160, 430), "Rear-Left: Pink RAMPS case + 400mm Z rod"),
        ("WhatsApp Image 2026-12-29 at 9.29.24 PM.jpeg", 6, -90, (100, 240), (90, 210), (210, 370), "Front Hotend: X_Carriage + E3D V6 + fans"),
    ]
    make_compare_sheet(items, sheet2, os.path.join(OUT, "compare_sheet_2.png"),
                       "Side-by-Side Comparison (2/2): Real Photos vs. Parametric As-Built CAD — Z Axis, RAMPS & Hotend")


if __name__ == "__main__":
    main()
