"""Roadside emergency radio-beacon stanchion with flashing amber dome (480x480x1750 mm)."""
import sand3d as s3d

CONCRETE = ("concrete", "#969288")
YELLOW = ("painted_metal", "#D4A624")
AMBER = ("light", "#FFAA22")
STEEL = ("brushed_steel", "#A4ACB4")


def build():
    parts = []
    with s3d.facets(14):
        parts.append(s3d.material(s3d.box("base_block", 480, 480, 220), *CONCRETE))
        parts.append(s3d.at(s3d.material(s3d.cylinder("callbox_post", 140, 1180), *YELLOW), z=220))
        parts.append(s3d.at(s3d.material(s3d.box("speaker_grille", 220, 120, 260), *YELLOW), z=900))
        parts.append(s3d.at(s3d.material(s3d.dome("beacon_dome", 200, 120), *AMBER), z=1400))
        parts.append(s3d.at(s3d.material(s3d.cylinder("whip_antenna", 24, 230), *STEEL), z=1520))
    return s3d.assembly("sat_dish_emergency_beacon", *parts)
