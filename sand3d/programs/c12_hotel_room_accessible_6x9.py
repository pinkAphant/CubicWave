"""Accessible guest room with 1200 mm entry and bathroom clearances."""
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
from c12_hotel_common import room

PIECE_META = {"scene_extras": {
    "entryClearMm": [1200, 2200], "bathroomClearMm": [1200, 2100],
    "windowClearMm": [3000, 1900], "curtainAsset": "c12_curtain_sheer_3m",
    "bedSideClearMm": 900,
}}

def build():
    return room("accessible")

if __name__ == "__main__":
    import sand3d as s3d
    s3d.export(build(), "out_sand3d/c12_hotel_room_accessible_6x9.glb")
