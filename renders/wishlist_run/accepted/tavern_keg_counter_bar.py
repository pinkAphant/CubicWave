"""Barrel-Supported Tavern Counter Bar 1680x760x1080 mm seated at z=0: two upright oak ale barrels supporting a thick walnut slab bar top with brass foot rail."""
import sand3d as s3d

OAK = ("oak", "#644026")
WALNUT = ("walnut", "#52321E")
BRASS = ("brass", "#D8A84E")

W, D, H = 1680, 760, 1080


def build():
    parts = []
    with s3d.facets(10):
        for i, bx in enumerate((-560, 560)):
            parts.append(s3d.at(s3d.material(s3d.cylinder("barrel_base_%d" % i, 420, 40), *OAK), x=bx, z=0))
            parts.append(s3d.at(s3d.material(s3d.cylinder("barrel_body_%d" % i, 400, 900), *OAK), x=bx, z=40))
            parts.append(s3d.at(s3d.material(s3d.cylinder("barrel_hoop_%d" % i, 420, 30), *BRASS), x=bx, z=480))
    parts.append(s3d.at(s3d.material(s3d.box("bar_top", W, D, 140), *WALNUT), z=940))
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("foot_rail", 36, 1400), *BRASS), x=-700, y=-320, z=200, ry=90))
    return s3d.assembly("tavern_keg_counter_bar", *parts)
