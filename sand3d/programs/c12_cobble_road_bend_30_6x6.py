"""Thirty-degree two-lane fan-laid cobble bend."""
import sand3d as s3d
from c12_cobble_bend_common import build_bend, PIECE_META

def build():
    return build_bend("c12_cobble_road_bend_30_6x6", 6000, 6000, 30)

if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/c12_cobble_road_bend_30_6x6.glb")
