"""One-to-four cobbled hill street with granite side gutters."""
import sand3d as s3d
from c12_cobble_hill_common import build_hill, PIECE_META

def build():
    return build_hill("slope")

if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/c12_cobble_hill_slope_6x6.glb")
