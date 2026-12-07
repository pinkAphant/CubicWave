"""Open three-metre roof-crown frame module."""
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
from c12_tower_common import crown

def build():
    return crown()

if __name__ == "__main__":
    import sand3d as s3d
    s3d.export(build(), "out_sand3d/c12_tower_crown_3x3.glb")
