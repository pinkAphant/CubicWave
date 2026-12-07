"""Three by nine metre guest corridor with runner and lighting."""
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
from c12_hotel_common import corridor

# Finish and luminaires only: the aligned structural floor owns the walk collider.
PIECE_META = {"colliderMode": "none"}

def build():
    return corridor()

if __name__ == "__main__":
    import sand3d as s3d
    s3d.export(build(), "out_sand3d/c12_hotel_corridor_3x9.glb")
