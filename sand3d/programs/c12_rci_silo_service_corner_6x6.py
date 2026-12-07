"""Silo/service corner with an enterable control room and articulated doors."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from c12_rci_builder import build_shape
PIECE_META = {"colliderMode": "box"}
def build(variant="medium"):
    return build_shape("silo_service_corner_6x6", variant)
if __name__ == "__main__":
    import sand3d as s3d
    s3d.export(build(), "out_sand3d/c12_rci_silo_service_corner_6x6.glb")
