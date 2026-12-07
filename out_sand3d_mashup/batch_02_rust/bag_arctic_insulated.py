"""Heavy arctic insulated mummy sleeping bag with thermal undermat 960x2180x300 mm."""
import sand3d as s3d

BAG = ("fabric", "#B84432")
LINER = ("fabric", "#323A44")
PAD = ("rubber", "#2B2E32")


def build():
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box("ground_pad", 960, 2180, 36), *PAD), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("bag_body", 920, 2020, 180), *BAG), y=-40, z=36))
    parts.append(s3d.at(s3d.material(s3d.box("folded_flap", 900, 260, 34), *LINER), y=670, z=216))
    with s3d.facets(12):
        parts.append(s3d.at(s3d.material(s3d.cylinder("pillow_roll", 160, 860), *BAG), x=-430, y=910, z=146, ry=90))
    return s3d.assembly("bag_arctic_insulated", *parts)
