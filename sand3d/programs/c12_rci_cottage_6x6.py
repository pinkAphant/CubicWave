"""Furnished 6 m x 6 m cottage with a gable roof and real rear access."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from c12_rci_builder import build_shape
PIECE_META = {"colliderMode": "box"}
def build(variant="medium"):
    return build_shape("cottage_6x6", variant)
if __name__ == "__main__":
    import sand3d as s3d
    s3d.export(build(), "out_sand3d/c12_rci_cottage_6x6.glb")
