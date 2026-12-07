"""Residential block: five plan types plus an exact two-house party-wall seam."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from c12_rci_scenes import build_zone_scene
PIECE_META = {"colliderMode": "box"}
def build(variant="medium"):
    return build_zone_scene("residential", variant)
if __name__ == "__main__":
    import sand3d as s3d
    s3d.export(build(), "out_sand3d/c12_rci_residential.glb")
