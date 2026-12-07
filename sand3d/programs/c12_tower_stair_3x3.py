"""Exact ten-riser, three-metre tower stair with a guarded exposed side."""
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
from c12_tower_common import stair

def build():
    return stair()

if __name__ == "__main__":
    import sand3d as s3d
    s3d.export(build(), "out_sand3d/c12_tower_stair_3x3.glb")
