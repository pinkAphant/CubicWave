"""Half 15 x 15 m C12 basketball court with one measured hoop and mount pad."""
import sand3d as s3d
from court_scene_kit import build_scene

PIECE_META = {"scene_extras": {"workOrder": "WO-C12-027", "classification": "C12-hybrid", "courtMm": [15000, 15000]}}


def build():
    return build_scene("basketball_half_court")


if __name__ == "__main__":
    s3d.export(build(), "delivery/urban-props-sports/basketball_half_court.glb")
