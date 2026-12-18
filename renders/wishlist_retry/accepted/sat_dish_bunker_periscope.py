"""Extendable bunker surface antenna & periscope mast seated at z=0."""
import sand3d as s3d

CONCRETE = ("concrete", "#8D8C87")
STEEL = ("steel", "#52565C")
GLASS = ("glass", "#CDE4EA")


def build():
    parts = []
    with s3d.facets(16):
        parts.append(s3d.material(s3d.cylinder("collar_pad", 420, 120), *CONCRETE))
        parts.append(s3d.at(s3d.material(s3d.cylinder("lower_tube", 140, 960), *STEEL), z=120))
        parts.append(s3d.at(s3d.material(s3d.cylinder("upper_tube", 96, 720), *STEEL), z=1080))
        parts.append(s3d.at(s3d.material(s3d.cylinder("rain_hood", 180, 50), *STEEL), z=1800))
        parts.append(s3d.at(s3d.material(s3d.cylinder("whip_aerial", 12, 480), *STEEL), x=120, z=120))
    parts.append(s3d.at(s3d.material(s3d.box("optical_prism", 110, 110, 160), *GLASS), x=90, z=1360))
    return s3d.assembly("sat_dish_bunker_periscope", *parts)
