"""Three-metre party-wall row house with exact side sockets and open stairs."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from c12_rci_builder import build_shape
PIECE_META = {"colliderMode": "box"}
def build(variant="medium"):
    return build_shape("row_house_3x6", variant)
if __name__ == "__main__":
    import sand3d as s3d
    s3d.export(build(), "out_sand3d/c12_rci_row_house_3x6.glb")
