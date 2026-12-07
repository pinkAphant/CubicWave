"""WO-C12-021/022 review scenes from the exact twelve-storey tower recipe."""
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from c12_review_scene_common import build_recipe_scene

RECIPE = "sand3d/recipes/skyscraper/tower-12-storey.json"


def build_view(view="exterior"):
    if view == "exterior":
        return build_recipe_scene(RECIPE, "c12_tower_review_exterior")
    if view == "cutaway":
        return build_recipe_scene(
            RECIPE, "c12_tower_review_twelve_storey_cutaway",
            predicate=lambda item: item["role"] != "exterior-aperture",
        )
    if view in ("lobby", "office"):
        storey = 0 if view == "lobby" else 3
        return build_recipe_scene(
            RECIPE, f"c12_tower_review_{view}_interior",
            predicate=lambda item: item.get("storey") == storey and item["role"] != "exterior-aperture",
        )
    raise ValueError(view)


def build():
    return build_view("exterior")
