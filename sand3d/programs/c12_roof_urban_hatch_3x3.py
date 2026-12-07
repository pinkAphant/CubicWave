"""Roof hatch cassette with a 1200 x 1500 mm clear opening and hinged leaf."""
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
from c12_roof_urban_common import hatch

PIECE_META = {
    "mass_kg": {"roof_hatch_hinge": 22.0},
    "scene_extras": {"roofOpeningMm": [1200, 1500], "hingeSweepDegrees": 95},
}


def build():
    return hatch()


if __name__ == "__main__":
    import sand3d as s3d
    s3d.export(build(), "out_sand3d/c12_roof_urban_hatch_3x3.glb")
