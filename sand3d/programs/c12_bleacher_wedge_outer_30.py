"""Exact 30-degree outer annular bleacher wedge, R=6000..9000 mm."""
import sand3d as s3d
from c12_bleacher_kit import build_wedge, meta

PIECE_META = meta(wedgeDegrees=30, innerRadiusMm=6000, outerRadiusMm=9000, seatingVariant="bench")
PIECE_META["colliderMode"] = "trimesh"


def build():
    return build_wedge(6000, "bench", "c12_bleacher_wedge_outer_30")


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/c12_bleacher_wedge_outer_30.glb")
