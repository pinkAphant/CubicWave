"""WO-C12-020 review scenes from the exact urban-service-roof recipe."""
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from c12_review_scene_common import build_recipe_scene

RECIPE = "sand3d/recipes/roofs/urban-service-roof.json"


def build_view(view="service"):
    if view == "service":
        return build_recipe_scene(RECIPE, "c12_roof_review_service")
    if view == "access":
        return build_recipe_scene(
            RECIPE, "c12_roof_review_access_cutaway",
            predicate=lambda item: item["role"] in ("roof-access", "exit-to-service-route"),
            hidden=("bulkhead_cap", "bulkhead_front", "bulkhead_left", "roof_door_leaf", "roof_door_handle"),
            joint_angles={"c12_roof_urban_access_3x3": {"roof_access_door": 85}},
        )
    raise ValueError(view)


def build():
    return build_view("service")
