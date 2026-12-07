"""Nine-metre clear, twelve-sector faceted ice dwelling shell (WO-C12-013).

Twelve 450 mm courses taper from a 9000 mm clear interior to a closed crown.
The 1800 x 2400 mm aperture at the 300-degree vertex and 300 mm crown vent are
actual cut geometry.  Every wedge is a trimesh collider, never a room-sealing box.
"""
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from c12_igloo_common import dome_parts

import sand3d as s3d

INTERIOR_DIAMETER_MM = 9000
ENTRY_ANGLE_DEG = 300
ENTRY_CLEAR_WIDTH_MM = 1800
ENTRY_CLEAR_HEIGHT_MM = 2400
VENT_DIAMETER_MM = 300
CROWN_RADIUS_MM = 1200
CROWN_THICKNESS_MM = 300

# z0, z1, outer radius z0/z1, inner radius z0/z1; all integer millimetres.
COURSES = (
    (0, 450, 5000, 5000, 4500, 4500),
    (450, 900, 5000, 4900, 4500, 4400),
    (900, 1350, 4900, 4750, 4400, 4250),
    (1350, 1800, 4750, 4550, 4250, 4050),
    (1800, 2250, 4550, 4300, 4050, 3800),
    (2250, 2700, 4300, 4000, 3800, 3500),
    (2700, 3150, 4000, 3650, 3500, 3150),
    (3150, 3600, 3650, 3250, 3150, 2750),
    (3600, 4050, 3250, 2800, 2750, 2300),
    (4050, 4500, 2800, 2300, 2300, 1800),
    (4500, 4950, 2300, 1750, 1800, 1250),
    (4950, 5400, 1750, 1200, 1250, 700),
)

PIECE_META = {
    "colliderMode": "trimesh",
    "roles": {"closed_crown": "roof"},
    "root_extras": {"workOrder": "WO-C12-013", "clearInteriorMm": 9000,
                    "entryApertureMm": [1800, 2400], "ventDiameterMm": 300},
}


def build():
    parts = dome_parts(COURSES, CROWN_RADIUS_MM, CROWN_THICKNESS_MM,
                       VENT_DIAMETER_MM, ENTRY_ANGLE_DEG,
                       ENTRY_CLEAR_WIDTH_MM, ENTRY_CLEAR_HEIGHT_MM)
    return s3d.assembly("c12_igloo_shell_9m", *parts)


if __name__ == "__main__":
    s3d.export(build(), "delivery/igloo/c12_igloo_shell_9m.glb")
