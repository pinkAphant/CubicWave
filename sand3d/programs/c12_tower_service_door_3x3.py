"""Service-core wall with a real 1000 mm doorway and hinged leaf."""
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
from c12_tower_common import service_door

PIECE_META = {"scene_extras": {"clearDoorMm": [1000, 2200], "functional": True}}

def build():
    return service_door()

if __name__ == "__main__":
    import sand3d as s3d
    s3d.export(build(), "out_sand3d/c12_tower_service_door_3x3.glb")
