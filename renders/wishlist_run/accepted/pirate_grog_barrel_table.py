"""Grog Barrel Pub Table 780x780x920 mm seated at z=0: oak rum barrel base, round planked tabletop, brass compass inlay, glass rum bottle."""
import sand3d as s3d

OAK = ("oak", "#6E482C")
BRASS = ("brass", "#D8A84E")
GLASS = ("glass", "#488848")


def build():
    parts = []
    with s3d.facets(12):
        parts.append(s3d.at(s3d.material(s3d.cylinder("barrel_base", 560, 760), *OAK), z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("tabletop", 780, 48), *OAK), z=760))
        parts.append(s3d.at(s3d.material(s3d.cylinder("compass_inlay", 220, 12), *BRASS), z=808))
        parts.append(s3d.at(s3d.material(s3d.cylinder("rum_bottle", 96, 220), *GLASS), x=220, y=120, z=808))
    return s3d.assembly("pirate_grog_barrel_table", *parts)
