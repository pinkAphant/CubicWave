"""Rust burlap survival sleeping bag with rolled headrest and hemp ties 920x2060x220 mm."""
import sand3d as s3d

BAG = ("fabric", "#9C845E")
LINER = ("fabric", "#786446")
ROPE = ("bark", "#5C442A")


def build():
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box("bag_body", 880, 1900, 130), *BAG), y=-40, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("folded_flap", 860, 260, 34), *LINER), y=610, z=130))
    with s3d.facets(12):
        parts.append(s3d.at(s3d.material(s3d.cylinder("pillow_roll", 160, 820), *BAG), x=-410, y=850, z=110, ry=90))
    parts.append(s3d.at(s3d.material(s3d.box("tie_strap_1", 900, 34, 144), *ROPE), y=-560, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("tie_strap_2", 900, 34, 144), *ROPE), y=180, z=0))
    return s3d.assembly("bag_burlap_bedroll", *parts)
