"""Heavy-pipe wasteland river-intake water pump station (1840x1280x2260mm)."""
import sand3d as s3d

MAIN = ("painted_metal", "#5C5850")
TRIM = ("painted_metal", "#B8442C")
STEEL = ("steel", "#2E3238")
GLASS = ("glass", "#D8F4FA")
WATER = ("light", "#48D8FF")
COPPER = ("copper", "#B86E3C")


def build():
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box("leg_-760_-480", 120, 120, 1084), *STEEL), x=-760, y=-480, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("leg_-760_480", 120, 120, 1084), *STEEL), x=-760, y=480, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("leg_760_-480", 120, 120, 1084), *STEEL), x=760, y=-480, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("leg_760_480", 120, 120, 1084), *STEEL), x=760, y=480, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("platform_deck", 1840, 1280, 96), *STEEL), z=1084))
    with s3d.facets(14):
        parts.append(s3d.at(s3d.material(s3d.cylinder("cistern_tank", 1435, 836), *MAIN), z=1180))
        parts.append(s3d.at(s3d.material(s3d.cone("cistern_roof", 1545, 244, d2=80), *TRIM), z=2016))
        parts.append(s3d.at(s3d.material(s3d.cylinder("outlet_pipe", 110, 1084), *WATER), z=0))
    return s3d.assembly("water_purifier_river_intake", *parts)
