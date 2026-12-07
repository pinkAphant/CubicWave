"""Generate WO-C12-011 queue, exact recipe, schematic, and source receipts.

Run from the repository root with the sand3d Python environment. This never invokes
build_and_check.py, c12_gate.py, Khronos validation, or the shared manifest.
"""
from __future__ import annotations

import json
import math
from pathlib import Path

import sand3d as s3d

from c12_rci_builder import build_shape, joint_names, zone_for_shape
from c12_rci_render import write_recipe_renders
from c12_rci_scenes import LAYOUTS, build_zone_scene
from c12_rci_spec import (EXPECTED_SHAPES, ROOT, VARIANTS, all_expanded_recipes,
                          expanded_recipe, rectangles_overlap)

DELIVERY = ROOT / "delivery" / "rci-shape-grammar"
FRAGMENT = ROOT / "sand3d" / "queue_fragments" / "WO-C12-011.json"


def measure_object(obj):
    faces = {side: s3d.bbox(obj, side).origin
             for side in ("-X", "+X", "-Y", "+Y", "-Z", "+Z")}
    meshes = [child for child in obj.root.children_recursive if child.type == "MESH"]
    triangles = 0
    for child in meshes:
        child.data.calc_loop_triangles()
        triangles += len(child.data.loop_triangles)
    bounds = [faces["-X"][0], faces["-Y"][1], faces["-Z"][2],
              faces["+X"][0], faces["+Y"][1], faces["+Z"][2]]
    dims = [bounds[3] - bounds[0], bounds[4] - bounds[1], bounds[5] - bounds[2]]
    return {
        "dims_mm": [round(v, 3) for v in dims],
        "bounds_mm": [round(v, 3) for v in bounds],
        "source_triangles": triangles,
        "mesh_nodes": len(meshes),
        "tri_budget": max(1000, int(math.ceil(triangles * 1.25 / 100)) * 100),
    }


def _cell_socket():
    zero = {"a": 0, "b": 0, "k": 0}
    return [{"kind": "cell", "yaw": 0,
             "mid_mm_exact": {"x": zero, "up": zero, "z_ground": zero}}]


def measure_shape(shape_id):
    s3d.empty_scene()
    zone = zone_for_shape(shape_id)
    recipe = expanded_recipe(zone, shape_id, "medium")
    obj = build_shape(shape_id, "medium")
    measured = measure_object(obj)
    entry = {
        "id": f"c12_rci_{shape_id}", "program": f"c12_rci_{shape_id}",
        "family": f"rci_{zone}", "out": f"c12_rci_{shape_id}.glb",
        "dims_mm": measured["dims_mm"], "joints": joint_names(recipe),
        "mass_kg": {}, "colliderMode": "box", "doorframe": False,
        "socketType": "building", "ok": True, "tri_budget": measured["tri_budget"],
        "sockets": _cell_socket(),
    }
    return entry, measured


def measure_scene(zone):
    s3d.empty_scene()
    obj = build_zone_scene(zone, "medium")
    measured = measure_object(obj)
    joints = []
    for shape_id, _x, _y, namespace in LAYOUTS[zone]:
        recipe = expanded_recipe(zone, shape_id, "medium")
        joints += joint_names(recipe, namespace=namespace)
    entry = {
        "id": f"c12_rci_{zone}", "program": f"c12_rci_{zone}",
        "family": "rci_scene", "out": f"c12_rci_{zone}.glb",
        "dims_mm": measured["dims_mm"], "joints": joints,
        "mass_kg": {}, "colliderMode": "box", "doorframe": False,
        "socketType": "scene", "ok": True, "tri_budget": measured["tri_budget"],
        "sockets": _cell_socket(),
    }
    return entry, measured


def validate_recipe(recipe):
    """Source-level collision/circulation checks, explicitly not a physics simulation."""
    problems = []
    walls = list(recipe["exterior"].values()) + recipe["partitions"]
    roles = set()
    for wall in walls:
        for opening in wall["openings"]:
            if opening["kind"] not in ("door", "rollup"):
                continue
            roles.add(opening.get("access"))
            if "leaf" not in opening:
                problems.append(f"{opening['id']}: missing articulated leaf")
            for item in recipe["furniture"]:
                if item["floor"] == wall.get("floor", 0) and rectangles_overlap(
                        opening["keep_clear_mm"], item["rect_mm"]):
                    problems.append(f"{item['id']} blocks {opening['id']}")
    if "front" not in roles or not ({"rear", "service"} & roles):
        problems.append("missing front or rear/service access")
    for route in recipe["pedestrian_routes"]:
        for item in recipe["furniture"]:
            if item["floor"] == route["floor"] and rectangles_overlap(
                    route["rect_mm"], item["rect_mm"]):
                problems.append(f"{item['id']} blocks {route['id']}")
    for stair in recipe["stairs"]:
        openings = [o for o in recipe["floor_openings"]
                    if o["floor"] == stair["target_floor"] and not o["capped"]]
        if not openings:
            problems.append(f"{stair['id']}: capped landing")
    return problems


def write_recipe_pack():
    recipes = all_expanded_recipes()
    out_dir = DELIVERY / "recipes"
    out_dir.mkdir(parents=True, exist_ok=True)
    for zone in EXPECTED_SHAPES:
        zone_recipes = [r for r in recipes if r["zone"] == zone]
        (out_dir / f"{zone}-expanded.json").write_text(
            json.dumps(zone_recipes, indent=2, sort_keys=True) + "\n")
    catalog = [{
        "shape_id": shape_id, "program": f"c12_rci_{shape_id}", "zone": zone,
        "variants": list(VARIANTS), "grammar": f"sand3d/recipes/rci/{zone}.json",
    } for zone, shapes in EXPECTED_SHAPES.items() for shape_id in shapes]
    (ROOT / "sand3d" / "recipes" / "rci" / "catalog.json").write_text(
        json.dumps(catalog, indent=2) + "\n")
    for recipe in recipes:
        if recipe["variant"] == "medium":
            write_recipe_renders(recipe, DELIVERY / "renders")
    return recipes


def write_receipts(entries, measurements, recipes):
    reports = []
    for recipe in recipes:
        problems = validate_recipe(recipe)
        reports.append({
            "id": recipe["id"], "source": recipe["source"],
            "source_level_status": "PASS" if not problems else "FAIL",
            "problems": problems, "runtime_physics_status": "NOT_RUN",
            "articulated_openings": sum(1 for wall in list(recipe["exterior"].values()) +
                                        recipe["partitions"] for opening in wall["openings"]
                                        if opening["kind"] in ("door", "rollup")),
            "furniture_count": len(recipe["furniture"]),
            "pedestrian_routes": recipe["pedestrian_routes"],
            "vehicle_routes": recipe["vehicle_routes"],
            "stairs": recipe["stairs"], "floor_openings": recipe["floor_openings"],
        })
    (DELIVERY / "collision-traversal.json").write_text(
        json.dumps({"scope": "source geometry and exact plan rectangles; not runtime physics",
                    "reports": reports}, indent=2) + "\n")
    summary = {
        "work_order": "WO-C12-011", "shape_count": sum(map(len, EXPECTED_SHAPES.values())),
        "variant_count": len(recipes), "queue_entry_count": len(entries),
        "source_plan_failures": sum(bool(r["problems"]) for r in reports),
        "measurements": measurements,
        "not_run": ["shared full build gate", "Khronos glTF validation", "C12 GLB gate",
                    "KHR3 reload", "runtime collision traversal", "shipped-GLB renders"],
    }
    (DELIVERY / "source-validation.json").write_text(json.dumps(summary, indent=2) + "\n")
    lines = [
        "# WO-C12-011 RCI shape grammar receipt", "",
        "## Delivered source pack", "",
        f"- {summary['shape_count']} standalone shape programs and three zone assemblies.",
        f"- {len(recipes)} deterministic expanded recipes: light, medium, and dense for every shape.",
        "- Segmented wall solids, articulated hinged/rollup leaves, real window apertures, uncapped stair openings, and deterministic furniture clearance solving.",
        "- Exact party-wall pitch and industrial vehicle approach rectangles are machine-readable.",
        "- Fourteen medium-plan SVGs and fourteen schematic axonometric SVGs are in `renders/`. They are source diagrams, not shipped-GLB renders.", "",
        "## Measured medium assemblies", "",
        "| Program | Dimensions mm (including accessories) | Source triangles | Budget | Mesh nodes |",
        "|---|---:|---:|---:|---:|",
    ]
    for entry, measured in zip(entries, measurements):
        lines.append(f"| {entry['id']} | {' x '.join(str(v) for v in measured['dims_mm'])} | "
                     f"{measured['source_triangles']} | {entry['tri_budget']} | {measured['mesh_nodes']} |")
    lines += ["", "## Verification boundary", "",
              "Source-level plan and real-geometry smoke tests are in `test_rci_shape_grammar.py`. "
              "The collision report covers exact door keep-clear zones, pedestrian rectangles, stair apertures, and vehicle routes; it is not a physics traversal.", "",
              "Not run in this worker: shared full build gate, Khronos validation, C12 GLB gate, KHR3 reload, runtime collision/joint sweeps, and shipped-GLB previews. "
              "The coordinator must merge `sand3d/queue_fragments/WO-C12-011.json` before running those gates.", ""]
    (DELIVERY / "README.md").write_text("\n".join(lines))


def main():
    DELIVERY.mkdir(parents=True, exist_ok=True)
    FRAGMENT.parent.mkdir(parents=True, exist_ok=True)
    recipes = write_recipe_pack()
    entries, measurements = [], []
    for shapes in EXPECTED_SHAPES.values():
        for shape_id in shapes:
            entry, measured = measure_shape(shape_id)
            entries.append(entry)
            measurements.append(measured)
            print(f"measured {entry['id']}: {measured['dims_mm']}, {measured['source_triangles']} tris", flush=True)
    for zone in EXPECTED_SHAPES:
        entry, measured = measure_scene(zone)
        entries.append(entry)
        measurements.append(measured)
        print(f"measured {entry['id']}: {measured['dims_mm']}, {measured['source_triangles']} tris", flush=True)
    FRAGMENT.write_text(json.dumps(entries, indent=2) + "\n")
    write_receipts(entries, measurements, recipes)
    print(f"wrote {FRAGMENT} and {DELIVERY}")


if __name__ == "__main__":
    main()
