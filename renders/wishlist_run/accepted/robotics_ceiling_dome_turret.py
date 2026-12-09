"""Ceiling-mounted armored dome security turret with twin pulse barrels."""
import sand3d as s3d

STEEL = ("steel", "#484C52")
DOME = ("painted_metal", "#C6BFB0")
BARREL = ("brushed_steel", "#34383E")
SENSOR = ("light", "#FF3828")


def build():
    parts = []
    with s3d.facets(18):
        flange = s3d.at(s3d.material(s3d.cylinder("ceiling_flange", 460, 24), *STEEL), z=0)
        parts.append(flange)
        dome = s3d.at(s3d.material(s3d.dome("armored_hemisphere", 380, 220), *DOME), z=24)
        parts.append(dome)
    for sx in (-1, 1):
        barrel = s3d.at(s3d.material(s3d.cylinder(f"pulse_barrel_{sx}", 44, 180), *BARREL), x=sx * 110, y=-120, z=120, rx=90)
        parts.append(barrel)
    slit = s3d.at(s3d.material(s3d.box("sensor_slit", 140, 24, 24), *SENSOR), y=-176, z=130)
    parts.append(slit)
    return s3d.assembly("robotics_ceiling_dome_turret", *parts)
