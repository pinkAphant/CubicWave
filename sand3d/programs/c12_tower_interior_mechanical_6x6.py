"""Rooftop mechanical pack with a clear central service walkway."""
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
from c12_tower_common import mechanical

def build():
    return mechanical()

if __name__ == "__main__":
    import sand3d as s3d
    s3d.export(build(), "out_sand3d/c12_tower_interior_mechanical_6x6.glb")
