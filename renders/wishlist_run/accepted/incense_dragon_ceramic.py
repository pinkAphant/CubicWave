"""Glazed ceramic dragon-head incense burner seated at z=0."""
import sand3d as s3d

CERAMIC = ("ceramic", "#38685C")
GOLD = ("brass", "#D4A446")


def build():
    parts = []
    with s3d.facets(12):
        basin = s3d.at(s3d.material(s3d.cylinder("lotus_catch_basin", 118, 28), *CERAMIC), z=0)
        parts.append(basin)
        head = s3d.at(s3d.material(s3d.cylinder("dragon_head", 82, 112), *CERAMIC), z=28)
        parts.append(head)
        jaw = s3d.at(s3d.material(s3d.box("open_jaw", 56, 48, 24), *CERAMIC), y=-42, z=104)
        parts.append(jaw)
        horn_l = s3d.at(s3d.material(s3d.cone("dragon_horn_l", 22, 44, d2=8), *GOLD), x=-24, y=8, z=140)
        horn_r = s3d.at(s3d.material(s3d.cone("dragon_horn_r", 22, 44, d2=8), *GOLD), x=24, y=8, z=140)
        parts.extend([horn_l, horn_r])
    return s3d.assembly("incense_dragon_ceramic", *parts)
