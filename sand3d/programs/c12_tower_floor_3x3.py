"""Repeatable 3 m structural floor cassette."""
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
from c12_tower_common import floor_3

def build():
    return floor_3()

if __name__ == "__main__":
    import sand3d as s3d
    s3d.export(build(), "out_sand3d/c12_tower_floor_3x3.glb")
