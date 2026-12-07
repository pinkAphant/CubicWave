"""Build Sand3D bleacher scenes directly from exact assembly recipes."""
import importlib
import json
from pathlib import Path

import sand3d as s3d

ROOT = Path(__file__).resolve().parents[2]
RECIPES = ROOT / "sand3d" / "recipes" / "stands"


def exact_float(coord):
    return (int(coord["a"]) + int(coord["b"]) * 3 ** 0.5) / (1 << int(coord["k"]))


def build_scene(recipe_name):
    recipe = json.loads((RECIPES / f"{recipe_name}.json").read_text())
    parts = []
    for index, placement in enumerate(recipe["placements"]):
        asset = placement["asset"]
        module = importlib.import_module(asset)
        obj = module.build()
        p = placement["pose"]
        if p["yaw"]:
            s3d.at(obj, rz=p["yaw"] * 30)
        s3d.transform(
            obj,
            x=exact_float(p["x"]),
            y=exact_float(p["z_ground"]),
            z=exact_float(p["up"]),
        )
        parts.append(obj)
    return s3d.assembly(f"c12_bleacher_scene_{recipe_name}", *parts)
