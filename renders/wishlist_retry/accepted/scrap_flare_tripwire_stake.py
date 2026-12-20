"""220x220x680 mm perimeter illumination flare tripwire stake seated at z=0: pointed picket stake clamped with two red signal-flare tubes and a spring-loaded striker clip."""
import sand3d as s3d

STEEL = ("steel", "#5C4030")
FLARE_RED = ("painted_metal", "#C43228")
BRASS = ("brass", "#C49A42")


def build():
    parts = []
    with s3d.facets(12):
        parts.append(s3d.at(s3d.material(s3d.cylinder("flare_tube_l", 44, 420), *FLARE_RED), x=-70, z=180))
        parts.append(s3d.at(s3d.material(s3d.cylinder("flare_tube_r", 44, 420), *FLARE_RED), x=70, z=180))
        parts.append(s3d.at(s3d.material(s3d.cylinder("striker_clip", 24, 220), *BRASS), z=460))
    parts.append(s3d.at(s3d.material(s3d.box("picket_stake", 24, 24, 560), *STEEL), z=0))
    parts.append(s3d.at(s3d.material(s3d.wedge("picket_point", 24, 24, 120), *STEEL), z=560))
    parts.append(s3d.at(s3d.material(s3d.box("clamp_bar", 180, 24, 30), *STEEL), z=240))
    return s3d.assembly("scrap_flare_tripwire_stake", *parts)
