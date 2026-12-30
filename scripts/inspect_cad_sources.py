#!/usr/bin/env python3
"""
Extract structured metadata, units, parameters, and STEP bounding boxes /
cylindrical diameters from all cad/hardware/sources/ and root SolidCraft/STEP files.
"""
import json
import os
import re
import zipfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "docs", "data", "cad_measurements.json")
os.makedirs(os.path.dirname(OUT), exist_ok=True)

PT_RE = re.compile(r"CARTESIAN_POINT\s*\(\s*'[^']*'\s*,\s*\(\s*([-+0-9.eE]+)\s*,\s*([-+0-9.eE]+)\s*,\s*([-+0-9.eE]+)\s*\)\s*\)")
CYL_RE = re.compile(r"CYLINDRICAL_SURFACE\s*\(\s*'[^']*'\s*,\s*#\d+\s*,\s*([-+0-9.eE]+)\s*\)")
AXIS2_RE = re.compile(r"AXIS2_PLACEMENT_3D\s*\(\s*'[^']*'\s*,\s*#(\d+)\s*,\s*#(\d+)\s*,")
PT_ID_RE = re.compile(r"#(\d+)\s*=\s*CARTESIAN_POINT\s*\(\s*'[^']*'\s*,\s*\(\s*([-+0-9.eE]+)\s*,\s*([-+0-9.eE]+)\s*,\s*([-+0-9.eE]+)\s*\)\s*\)")
DIR_ID_RE = re.compile(r"#(\d+)\s*=\s*DIRECTION\s*\(\s*'[^']*'\s*,\s*\(\s*([-+0-9.eE]+)\s*,\s*([-+0-9.eE]+)\s*,\s*([-+0-9.eE]+)\s*\)\s*\)")
CYL_FULL_RE = re.compile(r"CYLINDRICAL_SURFACE\s*\(\s*'[^']*'\s*,\s*#(\d+)\s*,\s*([-+0-9.eE]+)\s*\)")


def parse_step(path):
    with open(path, "r", encoding="utf-8", errors="ignore") as fh:
        txt = fh.read()
    # Header info
    hm = re.search(r"HEADER;(.*?)ENDSEC;", txt, re.S)
    header = hm.group(1).strip()[:500] if hm else ""
    # Unit detection
    unit = "UNKNOWN"
    if re.search(r"SI_UNIT\s*\(\s*\.MILLI\.\s*,\s*\.METRE\.\s*\)", txt):
        unit = "mm"
    elif re.search(r"CONVERSION_BASED_UNIT\s*\(\s*'INCH'", txt, re.I):
        unit = "inch"
    elif re.search(r"LENGTH_UNIT\(\)[^;]*SI_UNIT\s*\(\s*\$\s*,\s*\.METRE\.\s*\)", txt):
        unit = "m"
    # Bounding box from CARTESIAN_POINTs (note: McMaster/assembly STEPs can have cable or origin points)
    pts = [(float(a), float(b), float(c)) for a, b, c in PT_RE.findall(txt)]
    bbox = None
    if pts:
        xs = [p[0] for p in pts]
        ys = [p[1] for p in pts]
        zs = [p[2] for p in pts]
        bbox = {
            "min": [round(min(xs), 3), round(min(ys), 3), round(min(zs), 3)],
            "max": [round(max(xs), 3), round(max(ys), 3), round(max(zs), 3)],
            "size": [round(max(xs) - min(xs), 3), round(max(ys) - min(ys), 3), round(max(zs) - min(zs), 3)],
            "point_count": len(pts),
        }
    # Cylindrical surfaces with radius
    cyls = sorted(set(round(float(r) * 2.0, 3) for r in CYL_RE.findall(txt)))
    # Check specific named McMaster product / units heuristic
    unit_note = ""
    if unit == "UNKNOWN" and os.path.basename(path).startswith("6627T67"):
        unit = "inch (inferred from 1.679 in = 42.65 mm NEMA17 face)"
        unit_note = "McMaster STEP without explicit unit tag found by regex"
    elif unit == "UNKNOWN" and os.path.basename(path) == "RAMPs14.stp":
        unit = "m (inferred from 0.244 x 0.066 x 0.335 m assembly envelope)"
    elif unit == "UNKNOWN":
        unit = "mm (assumed/verified against standard dimensions)"

    return {
        "file": os.path.relpath(path, ROOT).replace("\\", "/"),
        "size_bytes": os.path.getsize(path),
        "unit": unit,
        "unit_note": unit_note,
        "bbox_raw": bbox,
        "cylinder_diameters_raw": cyls[:40],
        "header_excerpt": " ".join(header.split())[:260],
    }


def parse_sc(path):
    with zipfile.ZipFile(path) as z:
        d = json.loads(z.read("document.json").decode("utf-8"))
    features_summary = []
    for feat in d.get("features", []):
        if isinstance(feat, dict):
            features_summary.append({
                "type": feat.get("type"),
                "name": feat.get("name"),
                "id": feat.get("id"),
            })
    return {
        "file": os.path.relpath(path, ROOT).replace("\\", "/"),
        "size_bytes": os.path.getsize(path),
        "name": d.get("name"),
        "units": d.get("units"),
        "format": d.get("format"),
        "params": d.get("params", []),
        "feature_count": len(features_summary),
        "features": features_summary[:40],
    }


def main():
    steps = {}
    scs = {}
    # Root CAD
    for fn in ["HyperCube_Z_Carriage_Printed_Bushing.step", "HyperCube_Z_Carriage_Printed_Bushing.sc", "HyperCube_Z_Bushing_Fit_Test_Ring.sc"]:
        p = os.path.join(ROOT, fn)
        if os.path.isfile(p):
            if fn.endswith(".step"):
                steps[fn] = parse_step(p)
            else:
                scs[fn] = parse_sc(p)
    # cad/hardware/sources/ folder
    cad_dir = os.path.join(ROOT, "cad", "hardware", "sources")
    for fn in sorted(os.listdir(cad_dir)):
        p = os.path.join(cad_dir, fn)
        if fn.lower().endswith((".step", ".stp")):
            steps[f"cad/hardware/sources/{fn}"] = parse_step(p)
        elif fn.lower().endswith(".sc"):
            scs[f"cad/hardware/sources/{fn}"] = parse_sc(p)

    # Also summarize root Z carriage redesign feature parameters from STEP/SC
    out = {"step_files": steps, "solidcraft_files": scs}
    with open(OUT, "w", encoding="utf-8") as fh:
        json.dump(out, fh, indent=2)
    print(f"Wrote {OUT}")
    for k, v in steps.items():
        sz = v["bbox_raw"]["size"] if v["bbox_raw"] else None
        print(f"STEP {k}: unit={v['unit']} size={sz} cyl_count={len(v['cylinder_diameters_raw'])}")
    for k, v in scs.items():
        print(f"SC   {k}: name={v['name']} units={v['units']} params={len(v['params'])} feats={v['feature_count']}")


if __name__ == "__main__":
    main()
