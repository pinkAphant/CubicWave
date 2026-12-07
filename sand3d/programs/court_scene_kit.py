"""Build court and dressed-street scenes from parameterized C12 recipes."""
import importlib
import json
from pathlib import Path

import sand3d as s3d

ROOT = Path(__file__).resolve().parents[2]
RECIPES = ROOT / "sand3d" / "recipes" / "sports"


def build_scene(recipe_name):
    recipe = json.loads((RECIPES / f"{recipe_name}.json").read_text())
    parts = []
    for placement in recipe["placements"]:
        asset = placement["asset"]
        module = importlib.import_module(asset)
        if placement["role"] == "court-tile":
            segments = []
            for p in placement.get("paint", []):
                segments.append((tuple(p["aMm"]), tuple(p["bMm"]), p["widthMm"]))
            obj = module.build(segments=segments, name=f"{asset}_variant")
        else:
            obj = module.build()
        p = placement["pose"]
        if p["yaw"]:
            s3d.at(obj, rz=p["yaw"] * 30)
        s3d.transform(obj, x=p["xMm"], y=p["zGroundMm"], z=p["upMm"])
        parts.append(obj)
    return s3d.assembly(f"court_scene_{recipe_name}", *parts)
