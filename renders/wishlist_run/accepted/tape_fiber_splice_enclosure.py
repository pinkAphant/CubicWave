"""Weatherproof roadside telecom fiber splice pedestal."""
import sand3d as s3d

GREEN = ("painted_metal", "#385E44")
CONCRETE = ("concrete", "#969288")
STEEL = ("brushed_steel", "#7A8088")


def build():
    parts = []
    with s3d.facets(14):
        pad = s3d.at(s3d.material(s3d.box("concrete_pad", 520, 380, 120), *CONCRETE), z=0)
        parts.append(pad)
        # Lower armored conduit entry collar
        collar = s3d.at(s3d.material(s3d.cylinder("conduit_collar", 220, 120), *STEEL), z=120)
        # Main cylindrical pillar
        pillar = s3d.at(s3d.material(s3d.cylinder("splice_pillar", 260, 820), *GREEN), z=240)
        # Dome-topped cap
        dome = s3d.at(s3d.material(s3d.dome("splice_dome", 280, 90), *GREEN), z=1060)
        parts.extend([collar, pillar, dome])

    return s3d.assembly("tape_fiber_splice_enclosure", *parts)
