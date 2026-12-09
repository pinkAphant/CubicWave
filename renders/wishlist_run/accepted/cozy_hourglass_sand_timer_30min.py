"""Turned-brass 30-minute sandglass timer on 3 pillars."""
import sand3d as s3d

WALNUT = ("walnut", "#4E301B")
BRASS = ("brass", "#E0B43E")
GLASS = ("glass", "#E6F4FA")
SAND = ("sand", "#E8D4A8")


def build():
    parts = []
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("base_cap", 114, 18), *WALNUT), z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("top_cap", 114, 18), *WALNUT), z=222))
        parts.append(s3d.at(s3d.material(s3d.cylinder("lower_bulb", 84, 104), *GLASS), z=18))
        parts.append(s3d.at(s3d.material(s3d.cone("lower_sand", 72, 48, d2=12), *SAND), z=18))
        parts.append(s3d.at(s3d.material(s3d.cylinder("upper_bulb", 84, 104), *GLASS), z=118))
        parts.append(s3d.at(s3d.material(s3d.cone("upper_sand", 12, 48, d2=72), *SAND), z=174))
        for i in range(3):
            import math
            ang = math.radians(i * 120)
            px = int(round(46 * math.cos(ang)))
            py = int(round(46 * math.sin(ang)))
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"pillar_{i}", 10, 204), *BRASS), x=px, y=py, z=18))
    return s3d.assembly("cozy_hourglass_sand_timer_30min", *parts)
