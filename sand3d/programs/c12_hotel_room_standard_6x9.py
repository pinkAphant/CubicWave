"""Complete standard guest room with real entry and bathroom doors."""
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
from c12_hotel_common import room

PIECE_META = {"scene_extras": {
    "entryClearMm": [1000, 2200], "bathroomClearMm": [900, 2100],
    "windowClearMm": [3000, 1900], "curtainAsset": "c12_curtain_blackout_3m",
    "luggageRouteClearMm": 1000,
}}

def build():
    return room("standard")

if __name__ == "__main__":
    import sand3d as s3d
    s3d.export(build(), "out_sand3d/c12_hotel_room_standard_6x9.glb")
