"""kit_spice_jar_single — small 8-gon glass spice jar with paprika sand core, label collar, shaker cap."""
import sand3d as s3d

GLASS = ("glass", "#DCEEF0")
PAPRIKA = ("sand", "#B83A26")
LABEL = ("plastic", "#F4EFE2")
CAP = ("glossy_plastic", "#C9342C")


def build():
    parts = []
    with s3d.facets(8):
        body = s3d.at(s3d.cylinder("spice_jar_glass_body", 56, 84), z=0)
        parts.append(s3d.material(body, *GLASS))
        core = s3d.at(s3d.cylinder("paprika_sand_core", 46, 62), z=8)
        parts.append(s3d.material(core, *PAPRIKA))
        collar = s3d.at(s3d.cylinder("cream_label_collar", 57, 30), z=26)
        parts.append(s3d.material(collar, *LABEL))
        cap = s3d.at(s3d.cylinder("crimson_shaker_cap", 56, 28), z=84)
        parts.append(s3d.material(cap, *CAP))
    return s3d.assembly("kit_spice_jar_single", *parts)
