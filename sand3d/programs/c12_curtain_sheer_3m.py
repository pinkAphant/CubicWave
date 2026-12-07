"""Sheer curtains with separate jointed faceted left and right panels."""
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
from c12_curtain_common import curtain

PIECE_META = {
    "mass_kg": {"curtain_sheer_left": 4.0, "curtain_sheer_right": 4.0},
    "scene_extras": {"windowWidthMm": 3000, "travelMm": 1350, "stackInsideBay": True},
}

def build():
    return curtain("sheer")

if __name__ == "__main__":
    import sand3d as s3d
    s3d.export(build(), "out_sand3d/c12_curtain_sheer_3m.glb")
