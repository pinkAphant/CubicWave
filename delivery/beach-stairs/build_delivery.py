"""Build only WO-C12-015 delivery GLBs from their isolated queue fragment."""
import importlib.util
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
DELIVERY = ROOT / "delivery" / "beach-stairs"
sys.path.insert(0, str(ROOT / "tools"))
sys.path.insert(0, str(ROOT / "sand3d"))
sys.path.insert(0, str(ROOT / "sand3d" / "programs"))

import sand3d as s3d
from build_and_check import world_extents_m
from export_khr import export_piece
from verify_kit import read_glb


def load(name):
    spec = importlib.util.spec_from_file_location(name, ROOT / "sand3d" / "programs" / f"{name}.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def main():
    entries = json.loads((ROOT / "sand3d" / "queue_fragments" / "WO-C12-015.json").read_text())
    receipt = []
    for entry in entries:
        s3d.empty_scene()
        module = load(entry["id"])
        obj = module.build()
        s3d.at(obj, z=0)
        path = DELIVERY / entry["out"]
        summary = export_piece(obj, path, meta=getattr(module, "PIECE_META", {}))
        doc, blob, errors = read_glb(path)
        if errors:
            raise RuntimeError(f"{entry['id']}: {errors}")
        lo, hi = world_extents_m(doc, blob)
        dims = sorted(round((hi[k] - lo[k]) * 1000, 3) for k in range(3))
        expected = sorted(entry["dims_mm"])
        if any(abs(a - b) > 0.05 for a, b in zip(dims, expected)):
            raise AssertionError(f"{entry['id']}: world dims {dims} != {expected}")
        if abs(lo[1]) > 1e-4:
            raise AssertionError(f"{entry['id']}: floor {lo[1]}")
        tris = sum(doc["accessors"][p["indices"]]["count"] // 3
                   for mesh in doc.get("meshes", []) for p in mesh["primitives"])
        if tris > entry["tri_budget"]:
            raise AssertionError(f"{entry['id']}: {tris} > {entry['tri_budget']}")
        if entry["id"] == "c12_stone_stair_3x6":
            tread_colliders = [n for n in doc["nodes"] if n.get("name", "").startswith("tread_")
                               and "collider" in (n.get("extensions", {}).get("KHR_physics_rigid_bodies", {}))]
            if len(tread_colliders) != 20:
                raise AssertionError(f"expected 20 tread colliders, got {len(tread_colliders)}")
        receipt.append({"id": entry["id"], "file": entry["out"], "worldDimsMm": dims,
                        "floorYmm": round(lo[1] * 1000, 6), "triangles": tris, **summary})
        print(f"PASS {entry['id']}: {dims} mm, {tris} tris, {summary['colliders']} colliders")
    (DELIVERY / "build_receipt.json").write_text(json.dumps(
        {"workOrder": "WO-C12-015", "queueFragment": "sand3d/queue_fragments/WO-C12-015.json",
         "pieces": receipt}, indent=2) + "\n")


if __name__ == "__main__":
    main()
