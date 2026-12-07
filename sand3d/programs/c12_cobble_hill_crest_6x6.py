"""Eight-segment convex cobbled transition onto the upper street datum."""
import sand3d as s3d
from c12_cobble_hill_common import build_hill, PIECE_META

def build():
    return build_hill("crest")

if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/c12_cobble_hill_crest_6x6.glb")
