"""Yellow biohazard chemical waste drum with bolted lid clamp ring 640x640x980 mm."""
import sand3d as s3d

DRUM = ("painted_metal", "#D6A828")
BAND = ("steel", "#2C3035")
CAP = ("painted_metal", "#B83228")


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
    return s3d.assembly("barrel_toxic_hazard", *parts)
