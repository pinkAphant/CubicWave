"""Tactical camo sleeping bag with foam ground pad and rolled hood 980x2160x260 mm."""
import sand3d as s3d

BAG = ("fabric", "#5A6248")
PAD = ("rubber", "#2D3033")
LINER = ("fabric", "#7C7456")


def build():
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box("ground_pad", 980, 2160, 36), *PAD), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("bag_body", 940, 2000, 130), *BAG), y=-40, z=36))
    parts.append(s3d.at(s3d.material(s3d.box("folded_flap", 920, 260, 34), *LINER), y=660, z=166))
    with s3d.facets(12):
        parts.append(s3d.at(s3d.material(s3d.cylinder("pillow_roll", 160, 880), *BAG), x=-440, y=900, z=146, ry=90))
    return s3d.assembly("bag_camo_tactical", *parts)
