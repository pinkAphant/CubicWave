"""WO-C12-010: small production scene for the C12 urban assembly contract.

Five deliberately separated regions demonstrate exact C12 squares, the exact
six-triangle ring, native 3 x 9 m rectangles, a touched vertical stack with a
modeled stair, and one exact-root/SO(3)-outer dock.  The only door is the real
articulated 900 x 2100 mm door from door_hinged_single.py.

Run from the repository root:
  .venv-sand3d/bin/python sand3d/programs/c12_urban_contract_scene.py --recipe
  .venv-sand3d/bin/python sand3d/programs/c12_urban_contract_scene.py --export
  .venv-sand3d/bin/python sand3d/programs/c12_urban_contract_scene.py --previews

The preview mode imports and redirects render_previews.render; it does not edit
shared tooling or invoke its default output directory.
"""
import argparse
import hashlib
import json
import math
import os
import re
import sys
from pathlib import Path

import sand3d as s3d

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "sand3d"))
sys.path.insert(0, str(ROOT / "sand3d" / "programs"))
sys.path.insert(0, str(ROOT / "tools"))

import door_hinged_single  # noqa: E402

RECIPE = ROOT / "sand3d" / "recipes" / "urban" / "c12_urban_contract_scene.json"
DELIVERY = ROOT / "delivery" / "urban-assembly-contract"
GLB = DELIVERY / "c12_urban_contract_scene.glb"
EXPORT_RECEIPT = ROOT / "out_sand3d" / "receipts" / "c12_urban_contract_scene_export.json"
SQRT3 = math.sqrt(3)
REGIONS = ("SQUARE DOOR", "TRIANGLE RING", "RECT 3X9", "VERTICAL CORE", "HYBRID DOCK")
SQUARE_A = (-18000, 0)
SQUARE_B = (-15000, 0)
RING = (-6000, 0)
RECT = (6000, 0)
CORE = (15000, 0)
DOCK = (-15000, 12000)
DOCK_QUAT = [0.0, 0.14780941112961063, 0.0, 0.9890158633619168]
DOCK_OFFSET = [3811.572248112763, 0.0, 3930.356710805001]
DOCK_ANGLE = math.degrees(2 * math.atan2(DOCK_QUAT[1], DOCK_QUAT[3]))

DECK = ("concrete", "#8ea2ad")
DECK_ALT = ("concrete", "#c3b68f")
TRI_DECKS = (("concrete", "#5f9ea0"), ("concrete", "#e39a6c"))
CORE_MAT = ("brushed_steel", "#566b7c")
TREAD_MAT = ("concrete", "#d4c7a1")
DOCK_MAT = ("oak", "#98734d")
WATER_MAT = ("painted_metal", "#4b8391")
LABEL_BACK = ("painted_metal", "#172635")
LABEL_FACE = ("light", "#f5e7b0")

PIECE_META = {
    "colliderMode": "trimesh",
    "scene_extras": {
        "workOrder": "WO-C12-010",
        "asset": "c12_urban_contract_scene",
        "regions": list(REGIONS),
        "recipe": "sand3d/recipes/urban/c12_urban_contract_scene.json",
        "placementClass": "c12-hybrid",
        "so3Boundary": "shore_to_water",
        "units": "metres; authored in millimetres",
        "liveCharacterTraversal": "NOT RUN",
    },
}


def ex(value=0, b=0, k=0):
    """Exact gate scalar: (a + b sqrt(3)) / 2**k, with integer coefficients."""
    if isinstance(value, tuple):
        a, b, k = value
    else:
        a = value
    return {"a": a, "b": b, "k": k}


def xyz(x, up, z):
    return {"x": ex(x), "up": ex(up), "z_ground": ex(z)}


def footprint(points):
    return [{"point_mm_exact": xyz(x, 0, z)} for x, z in points]


def rect_footprint(hx, hz):
    return footprint([(-hx, -hz), (hx, -hz), (hx, hz), (-hx, hz)])


def volume(x0, up0, z0, x1, up1, z1):
    return {"min_mm_exact": xyz(x0, up0, z0), "max_mm_exact": xyz(x1, up1, z1)}


def socket(x, up, z, yaw=0, kind="cell"):
    return {"kind": kind, "mid_mm_exact": xyz(x, up, z), "yaw": yaw}


def pose(x, z, up=0, yaw=0):
    return {"translation_mm_exact": xyz(x, up, z), "yaw": yaw}


def instance(ident, piece, x, z, up=0, yaw=0, joints=None):
    row = {"id": ident, "piece": piece, "pose": pose(x, z, up, yaw)}
    if joints:
        row["functional_joints"] = joints
    return row


def ref(ident, name):
    return {"instance": ident, "socket": name}


def connection(a, b, kind="edge", boundary=None):
    row = {"a": ref(*a), "b": ref(*b), "kind": kind}
    if boundary:
        row["boundary"] = boundary
    return row


def recipe_document():
    square_sockets = {
        "east": socket(1500, 200, 0, 9, "edge"),
        "west": socket(-1500, 200, 0, 3, "edge"),
        "north": socket(0, 200, 1500, 0, "edge"),
        "south": socket(0, 200, -1500, 6, "edge"),
    }
    pieces = {
        "square_contract": {
            "placement_class": "c12", "footprint_mm_exact": rect_footprint(1500, 1500),
            "up_mm_exact": {"min": ex(0), "max": ex(200)}, "sockets": square_sockets,
        },
        "triangle_contract": {
            "placement_class": "c12",
            "footprint_mm_exact": footprint([
                (-1500, (0, -500, 0)), (1500, (0, -500, 0)), (0, (0, 1000, 0)),
            ]),
            "up_mm_exact": {"min": ex(0), "max": ex(200)},
            "sockets": {
                "left": socket(-750, 200, (0, 250, 0), 2, "edge"),
                "right": socket(750, 200, (0, 250, 0), 10, "edge"),
            },
        },
        "rectangle_3x9_contract": {
            "placement_class": "c12", "footprint_mm_exact": rect_footprint(1500, 4500),
            "up_mm_exact": {"min": ex(0), "max": ex(200)},
            "sockets": {
                "north": socket(0, 200, 4500, 0, "edge"),
                "south": socket(0, 200, -4500, 6, "edge"),
            },
        },
        "door_contract": {
            "placement_class": "c12", "footprint_mm_exact": rect_footprint(1500, 100),
            "up_mm_exact": {"min": ex(0), "max": ex(3000)},
            "sockets": {"door": socket(0, 0, 0, 0, "edge")},
            "apertures": {"walkthrough": volume(-450, 0, -150, 450, 2100, 150)},
            "joints": ["leaf_hinge"],
        },
        "core_ground_contract": {
            "placement_class": "c12", "footprint_mm_exact": rect_footprint(1500, 1500),
            "up_mm_exact": {"min": ex(0), "max": ex(200)},
            "sockets": {
                "stack_top": socket(0, 200, 0, 0, "top"),
                "stair_bottom": socket(1500, 200, -3000, 9),
            },
        },
        "core_pedestal_contract": {
            "placement_class": "c12", "footprint_mm_exact": rect_footprint(750, 750),
            "up_mm_exact": {"min": ex(200), "max": ex(2800)},
            "sockets": {
                "stack_bottom": socket(0, 200, 0, 0, "top"),
                "stack_top": socket(0, 2800, 0, 0, "top"),
            },
        },
        "core_upper_contract": {
            "placement_class": "c12", "footprint_mm_exact": rect_footprint(1500, 1500),
            "up_mm_exact": {"min": ex(0), "max": ex(200)},
            "sockets": {
                "stack_bottom": socket(0, 0, 0, 0, "top"),
                "stair_top": socket(1500, 200, 3000, 9),
            },
        },
        "core_stair_contract": {
            "placement_class": "c12", "footprint_mm_exact": rect_footprint(1500, 3000),
            "up_mm_exact": {"min": ex(200), "max": ex(3000)},
            "sockets": {
                "bottom": socket(-1500, 200, -3000, 9),
                "top": socket(-1500, 3000, 3000, 9),
            },
            "apertures": {
                "bottom_clear": volume(-1600, 200, -3100, -1400, 2200, -2900),
                "top_clear": volume(-1600, 3000, 2900, -1400, 5000, 3100),
            },
        },
        "hybrid_root_contract": {
            "placement_class": "c12", "footprint_mm_exact": rect_footprint(1500, 1500),
            "up_mm_exact": {"min": ex(0), "max": ex(200)},
            "sockets": {"northeast": socket(1500, 200, 1500, 0)},
        },
        "water_deck_contract": {
            "placement_class": "c12-hybrid", "footprint_mm_exact": rect_footprint(1500, 3000),
            "up_mm_exact": {"min": ex(0), "max": ex(200)},
            "sockets": {"shore": socket(-1500, 200, -3000, 0)},
        },
    }

    instances = [
        instance("square_a", "square_contract", *SQUARE_A),
        instance("square_b", "square_contract", *SQUARE_B),
        instance("square_door", "door_contract", SQUARE_A[0], 1600, 200, joints=["leaf_hinge"]),
    ]
    ring_layout = [
        (0, (0, 1000, 0), 6), (1500, (0, 500, 0), 4),
        (1500, (0, -500, 0), 2), (0, (0, -1000, 0), 0),
        (-1500, (0, -500, 0), 10), (-1500, (0, 500, 0), 8),
    ]
    for i, (x, z, yaw) in enumerate(ring_layout):
        instances.append(instance(f"tri_{i}", "triangle_contract", RING[0] + x, 0, yaw=yaw))
        # Add the region offset after construction so the exact radical remains intact.
        instances[-1]["pose"]["translation_mm_exact"]["z_ground"] = ex(RING[1] + z[0], z[1], z[2])
    instances += [
        instance("rect_a", "rectangle_3x9_contract", RECT[0], -4500),
        instance("rect_b", "rectangle_3x9_contract", RECT[0], 4500),
        instance("core_ground", "core_ground_contract", *CORE),
        instance("core_pedestal", "core_pedestal_contract", *CORE),
        instance("core_upper", "core_upper_contract", CORE[0], CORE[1], 2800),
        instance("core_stair", "core_stair_contract", CORE[0] + 3000, CORE[1]),
        instance("dock_root", "hybrid_root_contract", *DOCK),
        {
            "id": "dock_water", "piece": "water_deck_contract", "placement_class": "c12-hybrid",
            "pose": {
                "translation_mm": [DOCK[0] + DOCK_OFFSET[0], 0.0, DOCK[1] + DOCK_OFFSET[2]],
                "rotation_quat_xyzw": DOCK_QUAT,
            },
        },
    ]
    connections = [connection(("square_a", "east"), ("square_b", "west"))]
    connections += [
        connection((f"tri_{i}", "left"), (f"tri_{(i + 1) % 6}", "right")) for i in range(6)
    ]
    connections += [
        connection(("rect_a", "north"), ("rect_b", "south")),
        connection(("core_ground", "stack_top"), ("core_pedestal", "stack_bottom"), "stack"),
        connection(("core_pedestal", "stack_top"), ("core_upper", "stack_bottom"), "stack"),
        connection(("dock_root", "northeast"), ("dock_water", "shore"), "cell", "shore_to_water"),
    ]
    return {
        "schema": 1, "id": "c12_urban_contract_scene", "placement_class": "c12-hybrid",
        "pieces": pieces, "storeys": [
            {"id": "ground", "floor_up_mm_exact": ex(200)},
            {"id": "upper", "floor_up_mm_exact": ex(3000)},
        ],
        "instances": instances, "connections": connections,
        "so3_boundaries": [{
            "name": "shore_to_water", "root": ref("dock_root", "northeast"),
            "outer": ref("dock_water", "shore"), "tolerance_mm": 0.001,
        }],
        "rooms": [
            {"id": "ground_room", "storey": "ground",
             "instances": ["square_door", "core_ground", "core_stair"]},
            {"id": "upper_room", "storey": "upper", "instances": ["core_upper", "core_stair"]},
        ],
        "circulation_links": [
            {
                "kind": "door", "joint": {"instance": "square_door", "name": "leaf_hinge"},
                "landings": [
                    {"instance": "square_door", "socket": "door", "room": "ground_room",
                     "aperture": "walkthrough"},
                    {"instance": "square_door", "socket": "door", "room": "ground_room",
                     "aperture": "walkthrough"},
                ],
            },
            {
                "kind": "stair", "landings": [
                    {"instance": "core_stair", "socket": "bottom", "room": "ground_room",
                     "aperture": "bottom_clear",
                     "room_socket": ref("core_ground", "stair_bottom")},
                    {"instance": "core_stair", "socket": "top", "room": "upper_room",
                     "aperture": "top_clear", "room_socket": ref("core_upper", "stair_top")},
                ],
            },
        ],
    }


def mat(ob, material, **kwargs):
    return s3d.material(ob, *material, **kwargs)


def box(name, w, d, h, x=0, y=0, z=0, material=DECK):
    return mat(s3d.at(s3d.box(name, w, d, h), x=x, y=y, z=z), material)


def put_c12(ob, x, z, up=0, yaw=0):
    return s3d.at(ob, x=x, y=-z, z=up, rz=-30 * yaw)


def label(prefix, text, x, y, z=0):
    plaque = box(f"{prefix}_label_plaque", max(2400, len(text) * 150), 500, 40,
                 x=x, y=y, z=z, material=LABEL_BACK)
    letters = s3d.extrude(f"{prefix}_label_text", s3d.text(text, 180), 12)
    letters = mat(s3d.at(letters, x=x, y=y, z=z + 40), LABEL_FACE)
    return s3d.group(f"{prefix}_label", plaque, letters)


def square_region():
    a = box("square_a_deck", 3000, 3000, 200, material=DECK)
    b = box("square_b_deck", 3000, 3000, 200, material=DECK_ALT)
    put_c12(a, *SQUARE_A)
    put_c12(b, *SQUARE_B)
    door = door_hinged_single.build()
    put_c12(door, SQUARE_A[0], 1600, 200)
    preview_angle = float(os.environ.get("C12_URBAN_DOOR_PREVIEW_ANGLE", "0"))
    if preview_angle:
        s3d.pose(door, preview_angle, joint="leaf_hinge")
    plaque = label("square", "SQUARE DOOR", -16500, 2500)
    return s3d.assembly("region_square_door", a, b, door, plaque)


def triangle_region():
    parts = []
    ring_layout = [
        (0, 1000 * SQRT3, 6), (1500, 500 * SQRT3, 4),
        (1500, -500 * SQRT3, 2), (0, -1000 * SQRT3, 0),
        (-1500, -500 * SQRT3, 10), (-1500, 500 * SQRT3, 8),
    ]
    # Sand3D Y is negative recipe z_ground.  Reverse the mapped profile to CCW.
    profile = s3d.poly([(-1500, 500 * SQRT3), (0, -1000 * SQRT3), (1500, 500 * SQRT3)])
    for i, (x, z, yaw) in enumerate(ring_layout):
        ob = mat(s3d.extrude(f"tri_{i}_deck", profile, 200), TRI_DECKS[i % 2])
        put_c12(ob, RING[0] + x, RING[1] + z, yaw=yaw)
        parts.append(ob)
    parts.append(label("triangle", "TRIANGLE RING", RING[0], 0))
    return s3d.assembly("region_triangle_ring", *parts)


def rectangle_region():
    a = box("rect_a_deck_3x9", 3000, 9000, 200, material=DECK)
    b = box("rect_b_deck_3x9", 3000, 9000, 200, material=DECK_ALT)
    put_c12(a, RECT[0], -4500)
    put_c12(b, RECT[0], 4500)
    plaque = label("rectangle", "RECT 3X9", 9500, 0)
    return s3d.assembly("region_native_rectangle", a, b, plaque)


def vertical_region():
    lower = box("core_ground_platform", 3000, 3000, 200, material=DECK)
    put_c12(lower, *CORE)
    columns = []
    for ix, x in enumerate((-500, 500)):
        for iy, y in enumerate((-500, 500)):
            column = box(f"core_pedestal_column_{ix}_{iy}", 300, 300, 2600, material=CORE_MAT)
            put_c12(column, CORE[0] + x, CORE[1] - y, 200)
            columns.append(column)
    upper = box("core_upper_platform", 3000, 3000, 200, material=DECK_ALT)
    put_c12(upper, *CORE, 2800)
    steps = []
    going = 6000 / 14
    for i in range(14):
        top = 200 + (i + 1) * 200
        y = 3000 - (i + 0.5) * going
        step = box(f"core_stair_tread_{i + 1:02d}", 3000, going, top - 200, material=TREAD_MAT)
        put_c12(step, CORE[0] + 3000, CORE[1] - y, 200)
        steps.append(step)
    plaque = label("core", "VERTICAL CORE", CORE[0], 4000)
    return s3d.assembly("region_vertical_core", lower, *columns, upper, *steps, plaque)


def dock_region():
    root = box("dock_root_deck", 3000, 3000, 200, material=DOCK_MAT)
    put_c12(root, *DOCK)
    water = box("dock_water_deck", 3000, 6000, 200, material=WATER_MAT)
    s3d.at(water, x=DOCK[0] + DOCK_OFFSET[0], y=-(DOCK[1] + DOCK_OFFSET[2]),
           z=0, rz=DOCK_ANGLE)
    plaque = label("dock", "HYBRID DOCK", DOCK[0], -DOCK[1] + 2500)
    return s3d.assembly("region_hybrid_dock", root, water, plaque)


def build():
    return s3d.assembly(
        "c12_urban_contract_scene", square_region(), triangle_region(),
        rectangle_region(), vertical_region(), dock_region(),
    )


def write_recipe():
    RECIPE.parent.mkdir(parents=True, exist_ok=True)
    RECIPE.write_text(json.dumps(recipe_document(), indent=2, sort_keys=True) + "\n")
    print(f"wrote {RECIPE.relative_to(ROOT)}")


def export_scene():
    from build_and_check import world_extents_m
    from export_khr import export_piece
    from verify_kit import read_glb

    s3d.empty_scene()
    obj = build()
    s3d.at(obj, z=0)
    summary = export_piece(obj, GLB, meta=PIECE_META)
    doc, blob, parse_errors = read_glb(GLB)
    lo, hi = world_extents_m(doc, blob)
    nodes = doc.get("nodes", [])
    names = [n.get("name", "") for n in nodes]
    tris = sum(doc["accessors"][p["indices"]]["count"] // 3
               for mesh in doc.get("meshes", []) for p in mesh["primitives"])
    physics = doc.get("extensions", {}).get("KHR_physics_rigid_bodies", {})
    physics_joints = physics.get("physicsJoints", [])
    finite_transforms = all(
        math.isfinite(float(v))
        for n in nodes for key in ("matrix", "translation", "rotation", "scale")
        for v in n.get(key, [])
    )
    suffix_names = [name for name in names if re.search(r"\.\d{3}$", name)]
    hinge_indices = [i for i, name in enumerate(names) if name == "leaf_hinge"]
    hinge_limits = []
    if len(hinge_indices) == 1 and len(physics_joints) == 1:
        hinge_limits = physics_joints[0].get("limits", [])
    problems = list(parse_errors)
    if len(hinge_indices) != 1:
        problems.append(f"expected exactly one leaf_hinge node, got {len(hinge_indices)}")
    if summary.get("physics_joints") != 1 or summary.get("animations") != 2:
        problems.append("expected one physics joint and two door animations")
    expected_limit = any(row.get("angularAxes") == [1] and row.get("min") == 0
                         and abs(row.get("max", 0) - math.pi / 2) < 1e-9 for row in hinge_limits)
    if not expected_limit:
        problems.append("leaf_hinge does not expose the expected 0..90 degree Y-axis limit")
    if not finite_transforms:
        problems.append("non-finite node transform")
    if suffix_names:
        problems.append(f"numeric node suffixes: {suffix_names}")
    if any("scale" in n for n in nodes):
        problems.append("node scale found; exporter contract requires implicit unit scale")
    if abs(lo[1]) > 1e-6:
        problems.append(f"scene floor is {lo[1]} m, expected 0")
    result = {
        "work_order": "WO-C12-010", "glb": str(GLB.relative_to(ROOT)),
        "bytes": GLB.stat().st_size, "sha256": hashlib.sha256(GLB.read_bytes()).hexdigest(),
        "nodes": len(nodes), "meshes": len(doc.get("meshes", [])), "triangles": tris,
        "extents_m": {"min": lo, "max": hi, "size": [hi[i] - lo[i] for i in range(3)]},
        "export_summary": summary, "leaf_hinge_nodes": len(hinge_indices),
        "leaf_hinge_limits": hinge_limits, "physics_joints": len(physics_joints),
        "animations": len(doc.get("animations", [])), "finite_transforms": finite_transforms,
        "numeric_suffix_names": suffix_names, "scene_extras": doc.get("scenes", [{}])[0].get("extras"),
        "ok": not problems, "errors": problems,
    }
    EXPORT_RECEIPT.parent.mkdir(parents=True, exist_ok=True)
    EXPORT_RECEIPT.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n")
    print(json.dumps(result, indent=2, sort_keys=True))
    if problems:
        raise RuntimeError("export verification failed: " + "; ".join(problems))


def render_scene_previews():
    import mathutils
    import render_previews as previews

    DELIVERY.mkdir(parents=True, exist_ok=True)
    previews.OUT = DELIVERY
    previews.mathutils = mathutils
    previews.DAYLIGHT = True
    original_bounds = previews.world_bounds
    views = [
        ("perspective.png", 35, 24, None),
        ("top.png", 0, 89.9, None),
        ("door_detail.png", 20, 22, ((-20200, -2800, 0), (-15800, 300, 3400))),
        ("vertical_detail.png", 125, 30, ((13000, -3200, 0), (20000, 3200, 3200))),
        ("dock_detail.png", 35, 38, ((-17000, -19500, 0), (-8000, -10000, 300))),
    ]
    for filename, az, el, bounds in views:
        s3d.empty_scene()
        if filename == "door_detail.png":
            os.environ["C12_URBAN_DOOR_PREVIEW_ANGLE"] = "70"
        else:
            os.environ.pop("C12_URBAN_DOOR_PREVIEW_ANGLE", None)
        if bounds:
            previews.world_bounds = lambda b=bounds: (mathutils.Vector(b[0]), mathutils.Vector(b[1]))
        else:
            previews.world_bounds = original_bounds
        previews.render("c12_urban_contract_scene", filename, az=az, el=el)
    os.environ.pop("C12_URBAN_DOOR_PREVIEW_ANGLE", None)
    previews.world_bounds = original_bounds
    print(f"rendered {len(views)} previews in {DELIVERY.relative_to(ROOT)}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--recipe", action="store_true", help="write the matching inline-piece recipe")
    parser.add_argument("--export", action="store_true", help="export and measure the production GLB")
    parser.add_argument("--previews", action="store_true", help="render five owned previews")
    args = parser.parse_args()
    if not (args.recipe or args.export or args.previews):
        parser.error("choose --recipe, --export, or --previews")
    if args.recipe:
        write_recipe()
    if args.export:
        export_scene()
    if args.previews:
        render_scene_previews()


if __name__ == "__main__":
    main()
