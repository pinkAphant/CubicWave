"""Tower lobby/retail podium pack with reception and lounge seating."""
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
from c12_tower_common import lobby

def build():
    return lobby()

if __name__ == "__main__":
    import sand3d as s3d
    s3d.export(build(), "out_sand3d/c12_tower_interior_lobby_6x6.glb")
