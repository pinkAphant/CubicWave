"""Classic Rust red crude-oil fuel barrel with rolling hoops and bung caps 620x620x940 mm."""
import sand3d as s3d

DRUM = ("painted_metal", "#B63228")
BAND = ("painted_metal", "#D8C8B4")
CAP = ("steel", "#3A3F45")


def build():
    parts = []
    with s3d.facets(14):
        parts.append(s3d.at(s3d.material(s3d.cylinder("drum_body", 590, 910), *DRUM), z=0))
        parts.append(s3d.at(s3d.material(s3d.torus("rim_bot", 604, 24), *BAND), z=12))
        parts.append(s3d.at(s3d.material(s3d.torus("hoop_1", 614, 26), *BAND), z=310))
        parts.append(s3d.at(s3d.material(s3d.torus("hoop_2", 614, 26), *BAND), z=610))
        parts.append(s3d.at(s3d.material(s3d.torus("rim_top", 604, 24), *BAND), z=900))
        parts.append(s3d.at(s3d.material(s3d.cylinder("bung_lg", 68, 34), *CAP), x=-140, z=910))
        parts.append(s3d.at(s3d.material(s3d.cylinder("bung_sm", 42, 30), *CAP), x=140, z=910))
    return s3d.assembly("barrel_red_oil", *parts)
