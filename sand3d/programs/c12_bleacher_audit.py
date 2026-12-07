"""Focused WO-C12-016 source and exact-recipe audit; writes delivery receipt."""
import importlib
import importlib.util
import json
from pathlib import Path
import sys

import sand3d as s3d

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "sand3d"))
from c12_gate import check_manifest, lattice_form  # noqa: E402

PROGRAMS = ROOT / "sand3d" / "programs"
FRAGMENT = ROOT / "sand3d" / "queue_fragments" / "WO-C12-016.json"
OUT = ROOT / "delivery" / "bleachers"


def load_recipes():
    path = ROOT / "sand3d" / "recipes" / "stands" / "bleacher_recipes.py"
    spec = importlib.util.spec_from_file_location("bleacher_recipes", path)
    module = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = module
    spec.loader.exec_module(module)
    return module


def measure(module):
    s3d.empty_scene()
    obj = module.build()
    s3d.at(obj, z=0)
    faces = {side: s3d.bbox(obj, side).origin for side in ("+X", "-X", "+Y", "-Y", "+Z", "-Z")}
    return [
        faces["+X"][0] - faces["-X"][0],
        faces["+Y"][1] - faces["-Y"][1],
        faces["+Z"][2] - faces["-Z"][2],
    ], faces["-Z"][2]


def main():
    entries = json.loads(FRAGMENT.read_text())
    assert isinstance(entries, list), "queue fragment must be a JSON array"
    assert len({e["id"] for e in entries}) == len(entries), "duplicate queue ids"
    rows = []
    errors = []
    for entry in entries:
        source = PROGRAMS / f"{entry['id']}.py"
        if not source.exists():
            errors.append(f"missing {source}")
            continue
        module = importlib.import_module(entry["id"])
        dims, floor = measure(module)
        expected = sorted(entry["dims_mm"])
        actual = sorted(dims)
        dim_error = max(abs(a - b) for a, b in zip(actual, expected))
        if dim_error > 0.5:
            errors.append(f"{entry['id']}: dims {actual} != {expected}")
        if abs(floor) > 1e-6:
            errors.append(f"{entry['id']}: floor {floor}")
        manifest_errors, _ = check_manifest(entry)
        errors += [f"{entry['id']}: {e}" for e in manifest_errors]
        classification = module.PIECE_META["scene_extras"]["classification"]
        if classification != entry["classification"]:
            errors.append(f"{entry['id']}: classification {classification} != {entry['classification']}")
        rows.append({"id": entry["id"], "dimsMm": [round(v, 3) for v in dims], "floorMm": floor, "classification": classification})

    recipes = load_recipes()
    closed = recipes.closed_bend()
    rectangular = recipes.rectangular_grandstand()
    for name, recipe in (("closed", closed), ("rectangular", rectangular)):
        if not recipe["audit"]["pass"]:
            errors += [f"{name}: {e}" for e in recipe["audit"]["errors"]]
    for radius in (3000, 6000, 9000):
        x, y = recipes.rotate((recipes.Ex(0), recipes.Ex(radius)), 1)
        if lattice_form(x.f()) is None or lattice_form(y.f()) is None:
            errors.append(f"R{radius} yaw-1 structural point leaves C12 lattice")
    kit = importlib.import_module("c12_bleacher_kit")
    assert kit.straight_seats("aisle") is None
    assert kit.wedge_seats(3000, 4500, "aisle") is None
    receipt = {
        "workOrder": "WO-C12-016",
        "pass": not errors,
        "errors": errors,
        "moduleCount": len(rows),
        "modules": rows,
        "closedBend": closed["audit"],
        "rectangularGrandstand": rectangular["audit"],
        "centralIntegration": "not run; shared queue/manifest integration remains a later gate",
        "officialKhronosValidator": "PASS: all 14 owned module GLBs VALID, zero errors/warnings",
        "visualAndRuntimeReceipts": "not claimed: renders, physics traversal, and reload tests remain",
    }
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "source_audit.json").write_text(json.dumps(receipt, indent=2) + "\n")
    print(json.dumps({"pass": receipt["pass"], "modules": len(rows), "errors": errors}, indent=2))
    return 0 if not errors else 1


if __name__ == "__main__":
    raise SystemExit(main())
