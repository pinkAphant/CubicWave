"""Sixty-degree narrow old-town cobble lane bend."""
import sand3d as s3d
from c12_cobble_bend_common import build_bend, PIECE_META

def build():
    return build_bend("c12_cobble_road_bend_60_3x3", 3000, 3000, 60)

if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/c12_cobble_road_bend_60_3x3.glb")
