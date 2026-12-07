"""Metric street-dressing assembly using the WO-C12-027 exact prop recipe."""
import sand3d as s3d
from court_scene_kit import build_scene

PIECE_META = {"scene_extras": {"workOrder": "WO-C12-027", "classification": "metric", "propCount": 11}}


def build():
    return build_scene("street_sports_dressing")


if __name__ == "__main__":
    s3d.export(build(), "delivery/urban-props-sports/street_sports_dressing.glb")
