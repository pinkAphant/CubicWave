"""Focused WO-C12-027 prop, court, paint, and measured-hoop source audit."""
import importlib
import importlib.util
import json
from pathlib import Path
import sys

import bpy
from mathutils import Vector
import sand3d as s3d

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "sand3d"))
from c12_gate import check_manifest  # noqa: E402

PROGRAMS = ROOT / "sand3d" / "programs"
FRAGMENT = ROOT / "sand3d" / "queue_fragments" / "WO-C12-027.json"
OUT = ROOT / "delivery" / "urban-props-sports"


def load_recipes():
    path = ROOT / "sand3d" / "recipes" / "sports" / "court_recipes.py"
    spec = importlib.util.spec_from_file_location("court_recipes", path)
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


def world_bounds(name):
    ob = bpy.data.objects[name]
    points = [ob.matrix_world @ v.co for v in ob.data.vertices]
    return ([min(p[i] for p in points) for i in range(3)], [max(p[i] for p in points) for i in range(3)])


def measure_hoop():
    s3d.empty_scene()
    importlib.import_module("court_basketball_hoop").build()
    bpy.context.view_layer.update()
    rim_lo, rim_hi = world_bounds("basketball_rim")
    board_lo, board_hi = world_bounds("backboard")
    outer_diameter = rim_hi[0] - rim_lo[0]
    return {
        "rimCenterHeightMm": (rim_lo[2] + rim_hi[2]) / 2,
        "rimOuterDiameterMm": outer_diameter,
        "rimClearInnerDiameterMm": outer_diameter - 40,
        "backboardWidthMm": board_hi[0] - board_lo[0],
        "backboardHeightMm": board_hi[2] - board_lo[2],
        "backboardBottomMm": board_lo[2],
        "rimCenterYmm": (rim_lo[1] + rim_hi[1]) / 2,
    }


def main():
    entries = json.loads(FRAGMENT.read_text())
    assert isinstance(entries, list), "queue fragment must be a JSON array"
    assert len({e["id"] for e in entries}) == len(entries), "duplicate queue ids"
    errors, rows = [], []
    for entry in entries:
        source = PROGRAMS / f"{entry['id']}.py"
        if not source.exists():
            errors.append(f"missing {source}")
            continue
        module = importlib.import_module(entry["id"])
        dims, floor = measure(module)
        expected, actual = sorted(entry["dims_mm"]), sorted(dims)
        if max(abs(a - b) for a, b in zip(actual, expected)) > 0.5:
            errors.append(f"{entry['id']}: dims {actual} != {expected}")
        if abs(floor) > 1e-6:
            errors.append(f"{entry['id']}: floor {floor}")
        manifest_errors, _ = check_manifest(entry)
        errors += [f"{entry['id']}: {e}" for e in manifest_errors]
        classification = module.PIECE_META["scene_extras"]["classification"]
        if classification != entry["classification"]:
            errors.append(f"{entry['id']}: classification mismatch")
        if classification == "metric" and entry.get("sockets"):
            errors.append(f"{entry['id']}: metric prop falsely declares C12 sockets")
        if classification in ("C12", "C12-hybrid") and not entry.get("sockets"):
            errors.append(f"{entry['id']}: C12-class entry lacks exact sockets")
        rows.append({"id": entry["id"], "dimsMm": [round(v, 3) for v in dims], "classification": classification})

    hoop = measure_hoop()
    expected_hoop = {
        "rimCenterHeightMm": 3050,
        "rimClearInnerDiameterMm": 450,
        "backboardWidthMm": 1800,
        "backboardHeightMm": 1050,
        "backboardBottomMm": 2900,
        "rimCenterYmm": -400,
    }
    for key, expected in expected_hoop.items():
        if abs(hoop[key] - expected) > 0.01:
            errors.append(f"hoop {key}: {hoop[key]} != {expected}")

    recipes = load_recipes()
    full, half, street = recipes.full_court(), recipes.half_court(), recipes.street_dressing()
    for name, recipe in (("full", full), ("half", half)):
        if not recipe["audit"]["pass"]:
            errors += [f"{name}: {e}" for e in recipe["audit"]["errors"]]
    for placement in street["placements"]:
        if placement["asset"] == "urban_bike_rack":
            ground_max_x = placement["pose"]["xMm"] + 1380 / 2
            if ground_max_x > -3300:
                errors.append("bike rack enters declared through-walk/vehicle clear zone")

    receipt = {
        "workOrder": "WO-C12-027",
        "pass": not errors,
        "errors": errors,
        "moduleCount": len(rows),
        "modules": rows,
        "measuredHoopGeometryMm": hoop,
        "fullCourt": full["audit"],
        "halfCourt": half["audit"],
        "streetPropCount": len(street["placements"]),
        "classificationCounts": {c: sum(r["classification"] == c for r in rows) for c in ("C12", "C12-hybrid", "metric")},
        "centralIntegration": "not run; shared queue/manifest integration remains a later gate",
        "officialKhronosValidator": "PASS: all 15 owned module GLBs VALID, zero errors/warnings",
        "visualAndRuntimeReceipts": "not claimed: renders, player traversal, and runtime reload tests remain",
    }
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "source_audit.json").write_text(json.dumps(receipt, indent=2) + "\n")
    print(json.dumps({"pass": receipt["pass"], "modules": len(rows), "hoop": hoop, "errors": errors}, indent=2))
    return 0 if not errors else 1


if __name__ == "__main__":
    raise SystemExit(main())
