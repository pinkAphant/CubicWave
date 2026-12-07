"""Four-cell office pack with two real jointed corridor doors."""
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
from c12_tower_common import cellular_office

PIECE_META = {"scene_extras": {"corridorClearMm": 900, "allDoorsFunctional": True}}

def build():
    return cellular_office()

if __name__ == "__main__":
    import sand3d as s3d
    s3d.export(build(), "out_sand3d/c12_tower_interior_cellular_office_6x6.glb")
