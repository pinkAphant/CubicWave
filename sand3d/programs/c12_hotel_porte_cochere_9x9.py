"""Nine-metre drive-under canopy with protected luggage unloading walk."""
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
from c12_hotel_common import porte_cochere

PIECE_META = {"scene_extras": {
    "vehicleEnvelopeMm": [2500, 2200, 5500],
    "driveClearHeightMm": 4000,
    "laneWidthMm": 5000,
    "coveredLuggageRouteMm": 1200,
}}

def build():
    return porte_cochere()

if __name__ == "__main__":
    import sand3d as s3d
    s3d.export(build(), "out_sand3d/c12_hotel_porte_cochere_9x9.glb")
