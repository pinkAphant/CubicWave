"""Five-bay rectangular grandstand with bench, seat, aisle, and accessible modules."""
import sand3d as s3d
from c12_bleacher_scene_kit import build_scene

PIECE_META = {"scene_extras": {"workOrder": "WO-C12-016", "classification": "C12", "stockBayCount": 5}}


def build():
    return build_scene("rectangular_grandstand")


if __name__ == "__main__":
    s3d.export(build(), "delivery/bleachers/rectangular_grandstand.glb")
