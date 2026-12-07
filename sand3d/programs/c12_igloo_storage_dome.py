"""Smaller open-entry storage dome using the main igloo's exact course language."""
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
import sand3d as s3d
from c12_igloo_common import SECTORS, dome_parts

CLEAR_HEIGHT_MM = 2100
HAS_OPEN_ENTRY = True
COURSES = (
    (0, 400, 2500, 2450, 2000, 1950),
    (400, 800, 2450, 2300, 1950, 1800),
    (800, 1200, 2300, 2050, 1800, 1550),
    (1200, 1600, 2050, 1750, 1550, 1250),
    (1600, 2000, 1750, 1350, 1250, 850),
    (2000, 2400, 1350, 900, 850, 400),
)
PIECE_META = {"colliderMode": "trimesh"}


def build():
    parts = dome_parts(COURSES, 900, 250, 180, entry_width=1400,
                       entry_height=CLEAR_HEIGHT_MM)
    return s3d.assembly("c12_igloo_storage_dome", *parts)


if __name__ == "__main__":
    s3d.export(build(), "delivery/igloo/c12_igloo_storage_dome.glb")
