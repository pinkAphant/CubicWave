"""Enterable restroom pack with jointed door, toilet and sink."""
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
from c12_tower_common import restroom

def build():
    return restroom()

if __name__ == "__main__":
    import sand3d as s3d
    s3d.export(build(), "out_sand3d/c12_tower_interior_restroom_3x3.glb")
