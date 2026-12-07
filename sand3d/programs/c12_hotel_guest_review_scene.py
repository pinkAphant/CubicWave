"""WO-C12-024 guest-floor and curtain reviews from the exact generated recipe."""
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from c12_review_scene_common import build_recipe_scene

RECIPE = "sand3d/recipes/hotel/guest-floor.json"


def standard_room_module(item):
    pose = item["pose_mm"]
    if pose["x_mm"] != -6000 or pose["yaw"] != 0:
        return False
    if item["role"] in ("guest-room-structure", "furnished-guest-room"):
        return pose["z_ground_mm"] == 4500
    if item["role"] == "working-window-curtains":
        return pose["z_ground_mm"] == 8800
    return False


def build_view(view="floor"):
    if view == "floor":
        return build_recipe_scene(RECIPE, "c12_hotel_guest_review_floor")
    if view == "room":
        return build_recipe_scene(
            RECIPE, "c12_hotel_guest_review_room_cutaway",
            predicate=standard_room_module, hidden=("room_left_wall",),
        )
    if view in ("curtain_closed", "curtain_open"):
        travel = 0 if view == "curtain_closed" else 1350
        return build_recipe_scene(
            RECIPE, f"c12_hotel_guest_review_{view}",
            predicate=standard_room_module, curtain_travel=travel,
        )
    raise ValueError(view)


def build():
    return build_view("floor")
