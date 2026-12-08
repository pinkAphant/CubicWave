"""Woven seagrass place setting with soup bowl, flatware, and amber goblet."""
import sand3d as s3d

OAK = ("oak", "#c8a97e")
CERAMIC = ("ceramic", "#faf7f2")
STEEL = ("brushed_steel", "#c2c8ce")
AMBER = ("glass", "#d97706")


def build():
    parts = []
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("braided_oak_placemat", 380, 12), *OAK), z=0))
        parts.append(s3d.at(s3d.material(s3d.cone("soup_bowl_foot", 90, 18, 150), *CERAMIC), x=-30, y=20, z=12))
        parts.append(s3d.at(s3d.material(s3d.cone("soup_bowl_body", 150, 75, 240), *CERAMIC), x=-30, y=20, z=30))
        parts.append(s3d.at(s3d.material(s3d.cylinder("fork_handle", 18, 150), *STEEL), x=-150, y=-20, z=12))
        parts.append(s3d.at(s3d.material(s3d.box("fork_head", 34, 48, 10), *STEEL), x=-150, y=70, z=12))
        parts.append(s3d.at(s3d.material(s3d.cylinder("knife_handle", 20, 150), *STEEL), x=150, y=-20, z=12))
        parts.append(s3d.at(s3d.material(s3d.box("knife_blade", 24, 110, 10), *STEEL), x=150, y=90, z=12))
        parts.append(s3d.at(s3d.material(s3d.cylinder("goblet_foot", 90, 12), *AMBER), x=110, y=110, z=12))
        parts.append(s3d.at(s3d.material(s3d.cylinder("goblet_stem", 18, 90), *AMBER), x=110, y=110, z=24))
        parts.append(s3d.at(s3d.material(s3d.cone("goblet_cup", 60, 110, 100), *AMBER), x=110, y=110, z=114))
    return s3d.assembly("thx_placemat_woven_charger_set", *parts)
