"""Blackout curtains with separate jointed faceted left and right panels."""
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
from c12_curtain_common import curtain

PIECE_META = {
    "mass_kg": {"curtain_blackout_left": 8.0, "curtain_blackout_right": 8.0},
    "scene_extras": {"windowWidthMm": 3000, "travelMm": 1350, "stackInsideBay": True},
}

def build():
    return curtain("blackout")

if __name__ == "__main__":
    import sand3d as s3d
    s3d.export(build(), "out_sand3d/c12_curtain_blackout_3m.glb")
