"""Six-metre lobby wall with large physical glazing and mullions."""
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
from c12_hotel_common import window_wall

def build():
    return window_wall()

if __name__ == "__main__":
    import sand3d as s3d
    s3d.export(build(), "out_sand3d/c12_hotel_window_6x3.glb")
