"""Floor cassette with an uncapped 1200 mm stair opening and side landing."""
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
from c12_tower_common import floor_stair

def build():
    return floor_stair()

if __name__ == "__main__":
    import sand3d as s3d
    s3d.export(build(), "out_sand3d/c12_tower_floor_stair_3x3.glb")
