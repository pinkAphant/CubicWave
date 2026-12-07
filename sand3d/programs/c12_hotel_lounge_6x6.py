"""Hotel lounge pack with sofas, chairs and central table."""
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
from c12_hotel_common import lounge

def build():
    return lounge()

if __name__ == "__main__":
    import sand3d as s3d
    s3d.export(build(), "out_sand3d/c12_hotel_lounge_6x6.glb")
