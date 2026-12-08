"""Roadside emergency radio-beacon stanchion with flashing amber dome."""
import sand3d as s3d

CONCRETE = ("concrete", "#969288")
YELLOW = ("painted_metal", "#D4A624")
STEEL = ("brushed_steel", "#A6ACB2")
AMBER = ("light", "#FFAA22")


def build():
    parts = []
    with s3d.facets(14):
        base = s3d.chamfer(s3d.box("concrete_base", 480, 480, 120), 12)
        parts.append(s3d.material(base, *CONCRETE))

        # Armored yellow speaker/callbox post
        post = s3d.at(s3d.box("beacon_post", 160, 160, 1280), z=120)
        callbox = s3d.at(s3d.box("speaker_callbox", 220, 180, 320), z=1080)
        parts.extend([s3d.material(post, *YELLOW), s3d.material(callbox, *YELLOW)])

        # Flashing amber dome on top
        dome = s3d.at(s3d.dome("amber_beacon_dome", 180, 140), z=1400)
        parts.append(s3d.material(dome, *AMBER))

        # Top whip antenna reaching z=1750
        with s3d.facets(8):
            antenna = s3d.at(s3d.cylinder("whip_antenna", 16, 350), z=1400)
            parts.append(s3d.material(antenna, *STEEL))

    return s3d.assembly("sat_dish_emergency_beacon", *parts)
