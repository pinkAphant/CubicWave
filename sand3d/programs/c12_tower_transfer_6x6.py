"""Six-metre transfer floor with three downstand beams."""
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
from c12_tower_common import transfer

def build():
    return transfer()

if __name__ == "__main__":
    import sand3d as s3d
    s3d.export(build(), "out_sand3d/c12_tower_transfer_6x6.glb")
