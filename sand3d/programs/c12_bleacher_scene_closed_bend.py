"""Closed 12-sector, 360-degree bleacher bend assembled from stock modules."""
import sand3d as s3d
from c12_bleacher_scene_kit import build_scene

PIECE_META = {"scene_extras": {"workOrder": "WO-C12-016", "classification": "C12", "closedSectors": 12}}


def build():
    return build_scene("closed_12_sector_bend")


if __name__ == "__main__":
    s3d.export(build(), "delivery/bleachers/closed_12_sector_bend.glb")
