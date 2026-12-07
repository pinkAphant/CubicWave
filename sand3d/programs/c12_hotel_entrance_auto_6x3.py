"""Automatic glazed lobby entrance with twin 1150 mm prismatic leaves."""
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
from c12_hotel_common import automatic_entrance

PIECE_META = {
    "mass_kg": {"hotel_entry_left": 38.0, "hotel_entry_right": 38.0},
    "scene_extras": {
        "controller": "hotelEntranceController",
        "clearOpeningMm": [2300, 2400],
        "jointTravelMm": 1150,
        "sensor": "dual approach plus aperture hold",
    },
}

def build():
    return automatic_entrance()

if __name__ == "__main__":
    import sand3d as s3d
    s3d.export(build(), "out_sand3d/c12_hotel_entrance_auto_6x3.glb")
