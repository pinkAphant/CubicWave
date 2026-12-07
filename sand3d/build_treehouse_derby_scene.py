"""Compose, export and verify the C12 Treefort Clubhouse & Downhill Soapbox Derby scene.

Run:  .venv-sand3d/bin/python sand3d/build_treehouse_derby_scene.py
"""
import importlib.util
import os
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))

import sand3d as s3d  # noqa: E402
from verify_kit import read_glb  # noqa: E402
from build_and_check import world_extents_m  # noqa: E402
from export_khr import export_piece  # noqa: E402

OUT = ROOT / "out_sand3d" / "c12_scene_treehouse_derby.glb"
SUFFIX = re.compile(r"\.\d{3}$")


def main():
    spec = importlib.util.spec_from_file_location(
        "c12_scene_treehouse_derby", ROOT / "sand3d" / "programs" / "c12_scene_treehouse_derby.py")
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)

    s3d.empty_scene()
    obj = m.build()
    s3d.at(obj, z=0)
    summary = export_piece(obj, OUT, meta={"colliderMode": "trimesh"})
    print(f"exported {OUT.name}: {summary['nodes']} nodes, {summary['colliders']} colliders, "
          f"{summary['physics_joints']} physics joints, {summary['animations']} animations")

    doc, blob, errs = read_glb(OUT)
    problems = [f"parse: {e}" for e in errs]
    lo, hi = world_extents_m(doc, blob)
    got = (lo[0] * 1000, hi[0] * 1000, lo[1] * 1000, hi[1] * 1000, lo[2] * 1000, hi[2] * 1000)
    if abs(lo[1]) > 1e-3:
        problems.append(f"world floor Y={lo[1]} m")
    scaled = [n.get("name") for n in doc.get("nodes", []) if "scale" in n]
    if scaled:
        problems.append(f"scale on nodes: {scaled}")
    dirty = [n.get("name") for n in doc.get("nodes", []) if SUFFIX.search(n.get("name", ""))]
    if dirty:
        problems.append(f".NNN name suffixes: {dirty[:8]}")
    tris = sum(doc["accessors"][p["indices"]]["count"] // 3
               for mesh in doc.get("meshes", []) for p in mesh["primitives"])

    verdict = "SKIPPED"
    tmp = Path(tempfile.mkdtemp(prefix="derby_validate_"))
    try:
        (tmp / OUT.name).symlink_to(OUT)
        env = {**os.environ, "GLTF_DIR": str(tmp), "REPORT_OUT": ""}
        r = subprocess.run(["bash", "tools/validate_external.sh"], cwd=ROOT,
                           env=env, capture_output=True, text=True)
        if "Verdict: VALID" in r.stdout and r.returncode == 0:
            verdict = "VALID"
        else:
            problems.append(f"validator rc={r.returncode}: {r.stdout[-400:]}")
    finally:
        shutil.rmtree(tmp, ignore_errors=True)

    print(f"world extents mm: x [{got[0]:.1f}, {got[1]:.1f}]  y [{got[2]:.1f}, {got[3]:.1f}]  "
          f"z [{got[4]:.1f}, {got[5]:.1f}]")
    print(f"tris: {tris}  nodes: {len(doc.get('nodes', []))}  bytes: {OUT.stat().st_size}  "
          f"validator: {verdict}")
    if problems:
        print("FAIL")
        for p in problems:
            print(" -", p)
        return 1
    print("PASS: c12_scene_treehouse_derby verified (world extents, floor 0, scale-free, Khronos VALID)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
