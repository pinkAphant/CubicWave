"""Functional stair-to-roof bulkhead with an uncapped shaft and side door."""
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
from c12_roof_urban_common import access

PIECE_META = {
    "mass_kg": {"roof_access_door": 32.0},
    "scene_extras": {
        "roofDatumMm": 3000,
        "stairRisers": 10,
        "stairRiseMm": 300,
        "stairGoingMm": 300,
        "clearDoorMm": [900, 2100],
        "doorSweep": "outward +X, clear of parapet and stair opening",
    },
}


def build():
    return access()


if __name__ == "__main__":
    import sand3d as s3d
    s3d.export(build(), "out_sand3d/c12_roof_urban_access_3x3.glb")
