"""Recipe-driven Sand3D review-scene construction for WO-C12-020..024.

The production recipes use the kit's authored Sand3D plan coordinates in their
``z_ground_mm`` fields. Review scenes preserve those exact placements and yaw
steps. Visibility filters and joint poses are review-only; asset sources are
never edited or re-authored here.
"""
import importlib
import json
from pathlib import Path

import bpy
import sand3d as s3d

ROOT = Path(__file__).resolve().parents[2]


def exact_float(coordinate):
    return (int(coordinate["a"]) + int(coordinate["b"]) * 3 ** 0.5) / (1 << int(coordinate["k"]))


def load_recipe(relative_path):
    recipe = json.loads((ROOT / relative_path).read_text())
    if recipe.get("schema") != "c12.composed-assembly/v1":
        raise ValueError(f"unexpected review recipe schema in {relative_path}")
    return recipe


def hide_prefixes(prefixes):
    """Hide review occluders after placement without mutating asset geometry."""
    for obj in bpy.data.objects:
        if obj.type == "MESH" and any(obj.name.startswith(prefix) for prefix in prefixes):
            obj.hide_render = True
            obj.hide_viewport = True


def build_recipe_scene(relative_path, scene_name, predicate=None, *, hidden=(), curtain_travel=None,
                       joint_angles=None):
    recipe = load_recipe(relative_path)
    parts = []
    for placement in recipe["modules"]:
        if predicate is not None and not predicate(placement):
            continue
        asset = placement["asset"]
        obj = importlib.import_module(asset).build()
        pose = placement["pose_mm"]
        exact = placement["pose_mm_exact"]
        if pose["yaw"]:
            s3d.at(obj, rz=pose["yaw"] * 30)
        s3d.transform(obj, x=exact_float(exact["x"]), y=exact_float(exact["z_ground"]),
                      z=exact_float(exact["up"]))
        if curtain_travel is not None and asset.startswith("c12_curtain_"):
            kind = "blackout" if "blackout" in asset else "sheer"
            s3d.pose(obj, curtain_travel, joint=f"curtain_{kind}_left")
            s3d.pose(obj, curtain_travel, joint=f"curtain_{kind}_right")
        for joint, angle in (joint_angles or {}).get(asset, {}).items():
            s3d.pose(obj, angle, joint=joint)
        parts.append(obj)
    root = s3d.assembly(scene_name, *parts)
    bpy.context.view_layer.update()
    hide_prefixes(hidden)
    return root
