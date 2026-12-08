"""Jousting Tilt Quintain 1320x620x2040 mm seated at z=0: heavy oak post with pivoting steel crossbar bearing a painted shield and hanging sandbag."""
import sand3d as s3d

OAK = ("oak", "#6E482C")
STEEL = ("steel", "#424850")
BLUE = ("painted_metal", "#244888")
BAG = ("fabric", "#8A6A42")


def build():
    parts = []
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("quintain_base", 420, 120), *OAK), z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("quintain_post", 180, 1920), *OAK), z=120))
        parts.append(s3d.at(s3d.material(s3d.cylinder("crossbar_hub", 220, 160), *STEEL), z=1480))
        parts.append(s3d.at(s3d.material(s3d.cylinder("crossbar", 64, 1320), *STEEL), x=-660, y=-110, z=1560, ry=90))
        parts.append(s3d.at(s3d.material(s3d.cylinder("shield_disc", 420, 48), *BLUE), x=420, y=-110, z=1560, rx=90))
        parts.append(s3d.at(s3d.material(s3d.cylinder("bag_rope", 24, 320), *OAK), x=-520, y=-110, z=1240))
        parts.append(s3d.at(s3d.material(s3d.cylinder("sandbag", 240, 340), *BAG), x=-520, y=-110, z=900))
    return s3d.assembly("training_lance_tilt_quintain", *parts)
