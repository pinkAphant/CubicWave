"""Pair of weighted planter poles with festoon cafe lights."""
import sand3d as s3d

OAK = ("oak", "#5C3A21")
STEEL = ("steel", "#1E2226")
LIGHT = ("light", "#FFE45E")
LEAF = ("leaf", "#2E6B34")


def build():
    parts = []
    with s3d.facets(8):
        for side, px in [("left", -1100), ("right", 1100)]:
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"barrel_planter_{side}", 320, 420), *OAK), x=px, z=0))
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"soil_{side}", 280, 30), *LEAF), x=px, z=420))
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"shepherd_hook_{side}", 36, 1980), *STEEL), x=px, z=450))
            parts.append(s3d.at(s3d.material(s3d.box(f"hook_arm_{side}", 220, 36, 36), *STEEL), x=px + (110 if px < 0 else -110), z=2364))
            parts.append(s3d.at(s3d.material(s3d.sphere(f"edison_globe_{side}", 110), *LIGHT), x=px + (200 if px < 0 else -200), z=2290))
    # Sagging festoon cable and bulbs between poles
    with s3d.facets(6):
        for i in range(5):
            t = i / 4.0
            bx = -900 + t * 1800
            bz = 2220 - 180 * (1 - (2 * t - 1) ** 2)
            parts.append(s3d.at(s3d.material(s3d.sphere(f"festoon_bulb_{i}", 70), *LIGHT), x=bx, z=bz))
    parts.append(s3d.at(s3d.material(s3d.box("festoon_cable", 2200, 16, 16), *STEEL), z=2260))
    return s3d.assembly("fest_lantern_string_bistro_poles", *parts)
