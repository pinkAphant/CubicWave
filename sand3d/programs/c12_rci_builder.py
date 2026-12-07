"""Build an expanded RCI recipe into an articulated sand3d assembly."""
from __future__ import annotations

import sand3d as s3d

from c12_rci_architecture import MATERIALS, build_floor, build_roof, build_stairs, build_wall
from c12_rci_features import build_feature
from c12_rci_furniture import build_furniture
from c12_rci_spec import EXPECTED_SHAPES, expanded_recipe


def zone_for_shape(shape_id):
    return next(zone for zone, shapes in EXPECTED_SHAPES.items() if shape_id in shapes)


def joint_names(recipe, namespace=None):
    namespace = namespace or recipe["shape_id"]
    names = []
    for wall in list(recipe["exterior"].values()) + recipe["partitions"]:
        for opening in wall["openings"]:
            if opening["kind"] == "door":
                names.append(f"{namespace}_{opening['id']}_hinge")
            elif opening["kind"] == "rollup":
                names.append(f"{namespace}_{opening['id']}_raise")
    return names


def build_recipe(recipe, namespace=None):
    namespace = namespace or recipe["shape_id"]
    zone = recipe["zone"]
    materials = MATERIALS[zone]
    w, d = recipe["size_mm"]
    storey_h = recipe["storey_height_mm"]
    foundation = recipe["foundation_height_mm"]
    parts = []

    for floor in range(recipe["storeys"]):
        base_z = floor * storey_h
        slab_thickness = foundation if floor == 0 else 200
        openings = [o for o in recipe["floor_openings"] if o["floor"] == floor]
        parts.append(build_floor(f"floor_{floor}", w, d, slab_thickness, base_z,
                                 openings, materials["floor"]))
        wall_base = base_z + slab_thickness
        wall_t = recipe["wall_thickness_mm"]
        placements = {
            "front": {"y": -d / 2 + wall_t / 2, "rz": 0},
            "rear": {"y": d / 2 - wall_t / 2, "rz": 180},
            "right": {"x": w / 2 - wall_t / 2, "rz": 90},
            "left": {"x": -w / 2 + wall_t / 2, "rz": -90},
        }
        for edge, wall in recipe["exterior"].items():
            obj = build_wall(wall, recipe["wall_height_mm"], wall_base, zone, namespace, floor)
            parts.append(s3d.at(obj, **placements[edge]))
        for wall in (p for p in recipe["partitions"] if p["floor"] == floor):
            obj = build_wall(wall, recipe["wall_height_mm"], wall_base, zone, namespace, floor)
            if wall["axis"] == "x":
                parts.append(s3d.at(obj, x=wall["center_mm"], y=wall["at_mm"]))
            else:
                parts.append(s3d.at(obj, x=wall["at_mm"], y=wall["center_mm"], rz=90))

    parts.extend(build_stairs(stair, storey_h, materials["floor"]) for stair in recipe["stairs"])
    parts.append(build_roof(recipe, zone))
    parts.extend(build_furniture(item) for item in recipe["furniture"])
    parts.extend(build_feature(feature, recipe, namespace, index)
                 for index, feature in enumerate(recipe["features"]))
    return s3d.assembly(f"c12_rci_{namespace}_{recipe['variant']}", *parts)


def build_shape(shape_id, variant="medium", namespace=None):
    recipe = expanded_recipe(zone_for_shape(shape_id), shape_id, variant)
    return build_recipe(recipe, namespace=namespace)
