"""Exact equilateral 3 m C12 triangular bleacher-plan infill deck."""
import sand3d as s3d
from c12_bleacher_kit import build_triangle_infill, meta

PIECE_META = meta(role="triangular-infill", sideMm=3000, heightExact="1500*sqrt(3)")
PIECE_META["colliderMode"] = "trimesh"


def build():
    return build_triangle_infill()


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/c12_bleacher_triangle_infill_3m.glb")
