"""Usable raised sleeping platform, access step, and open cold-storage niche."""
import math
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
import sand3d as s3d
from c12_igloo_common import ICE

SLEEPING_PLATFORM_TOP_MM = 450
NICHE_OPEN_FRONT = True
WOOD = ("pine", "#B69A73")
FABRIC = ("fabric", "#73858A")
ENTRY_ANGLE_DEG = 300

# World-frame bounds used by both construction and the source clearance test.
PLATFORM_BOUNDS = (-3200, -300, 400, 2200)
STEP_BOUNDS = (-2300, -700, -200, 400)
NICHE_BOUNDS = (900, 2500, 1100, 2300)
ENTRY_KEEP_OUT_BOUNDS = (PLATFORM_BOUNDS, STEP_BOUNDS, NICHE_BOUNDS)


def overlaps_entry(bounds):
    """Conservative AABB test against the 2 m-wide radial entrance corridor."""
    x0, x1, y0, y1 = bounds
    theta = math.radians(ENTRY_ANGLE_DEG)
    radial = (math.cos(theta), math.sin(theta))
    tangent = (-radial[1], radial[0])
    coordinates = []
    for x, y in ((x0, y0), (x0, y1), (x1, y0), (x1, y1)):
        coordinates.append((x * radial[0] + y * radial[1],
                            x * tangent[0] + y * tangent[1]))
    r0 = min(p[0] for p in coordinates)
    r1 = max(p[0] for p in coordinates)
    t0 = min(p[1] for p in coordinates)
    t1 = max(p[1] for p in coordinates)
    return r1 > 0 and r0 < 6500 and t1 > -1000 and t0 < 1000


def build():
    platform = s3d.at(s3d.box("sleeping_platform", 2900, 1800, 400), x=-1750, y=1300)
    mattress = s3d.at(s3d.box("sleeping_pelt", 2700, 1600, 50), x=-1750, y=1300, z=400)
    step = s3d.at(s3d.box("sleeping_platform_step", 1600, 600, 225), x=-1500, y=100)
    s3d.material(platform, *WOOD)
    s3d.material(step, *WOOD)
    s3d.material(mattress, *FABRIC)

    # An open-front recessed ice chest: side walls, back, base and a mid shelf.
    back = s3d.at(s3d.box("cold_storage_niche_back", 1600, 250, 1500), x=1700, y=2175)
    left = s3d.at(s3d.box("cold_storage_niche_left", 250, 950, 1500), x=1025, y=1575)
    right = s3d.at(s3d.box("cold_storage_niche_right", 250, 950, 1500), x=2375, y=1575)
    base = s3d.at(s3d.box("cold_storage_niche_base", 1100, 950, 150), x=1700, y=1575)
    shelf = s3d.at(s3d.box("cold_storage_niche_shelf", 1100, 950, 120), x=1700, y=1575, z=700)
    for part in (back, left, right, base, shelf):
        s3d.material(part, *ICE)
    return s3d.assembly("c12_igloo_furniture", platform, mattress, step,
                        back, left, right, base, shelf)


if __name__ == "__main__":
    s3d.export(build(), "delivery/igloo/c12_igloo_furniture.glb")
