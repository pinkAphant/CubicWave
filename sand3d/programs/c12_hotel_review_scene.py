"""WO-C12-023 arrival and lobby reviews from the exact chain-hotel recipe."""
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from c12_review_scene_common import build_recipe_scene

RECIPE = "sand3d/recipes/hotel/chain-hotel.json"


def build_view(view="arrival"):
    if view == "arrival":
        return build_recipe_scene(RECIPE, "c12_hotel_review_arrival")
    if view == "lobby":
        omitted = {"glazed-lobby", "glazed-rear", "automatic-lobby-entrance", "chain-identity"}
        return build_recipe_scene(
            RECIPE, "c12_hotel_review_lobby_cutaway",
            predicate=lambda item: item["role"] not in omitted,
            hidden=("canopy_roof", "canopy_fascia"),
        )
    raise ValueError(view)


def build():
    return build_view("arrival")
