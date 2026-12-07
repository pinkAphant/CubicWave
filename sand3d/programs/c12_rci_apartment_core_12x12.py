"""Compact 12 m apartment stair core with furnished multi-storey variants."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from c12_rci_builder import build_shape
PIECE_META = {"colliderMode": "box"}
def build(variant="medium"):
    return build_shape("apartment_core_12x12", variant)
if __name__ == "__main__":
    import sand3d as s3d
    s3d.export(build(), "out_sand3d/c12_rci_apartment_core_12x12.glb")
