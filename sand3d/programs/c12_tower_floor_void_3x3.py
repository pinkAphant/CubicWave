"""Perimeter-only floor cassette for reserved lift or escalator shafts."""
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
from c12_tower_common import floor_void

def build():
    return floor_void()

if __name__ == "__main__":
    import sand3d as s3d
    s3d.export(build(), "out_sand3d/c12_tower_floor_void_3x3.glb")
