"""Exact 30-degree inner annular stepped-aisle wedge, R=3000..6000 mm."""
import sand3d as s3d
from c12_bleacher_kit import build_wedge, meta

PIECE_META = meta(wedgeDegrees=30, innerRadiusMm=3000, outerRadiusMm=6000, circulation="stepped-aisle", seatCollidersInAisle=0)
PIECE_META["colliderMode"] = "trimesh"


def build():
    return build_wedge(3000, "aisle", "c12_bleacher_wedge_inner_aisle_30")


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/c12_bleacher_wedge_inner_aisle_30.glb")
