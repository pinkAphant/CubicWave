"""Eight-segment concave cobbled transition from flat street to hill grade."""
import sand3d as s3d
from c12_cobble_hill_common import build_hill, PIECE_META

def build():
    return build_hill("toe")

if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/c12_cobble_hill_toe_6x6.glb")
