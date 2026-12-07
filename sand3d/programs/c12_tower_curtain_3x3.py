"""Three-metre curtain-wall bay with real glass and metal mullions."""
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
from c12_tower_common import curtain

def build():
    return curtain()

if __name__ == "__main__":
    import sand3d as s3d
    s3d.export(build(), "out_sand3d/c12_tower_curtain_3x3.glb")
