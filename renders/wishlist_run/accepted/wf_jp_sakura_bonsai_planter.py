"""Blooming sakura cherry-blossom bonsai in ceramic tray seated at z=0."""
import sand3d as s3d

CERAMIC = ("ceramic", "#3A424A")
BARK = ("bark", "#4F3524")
LEAF = ("leaf", "#FFB7D5")


def build():
    parts = []
    with s3d.facets(12):
        parts.append(s3d.at(s3d.material(s3d.cylinder("bonsai_pot", 260, 110), *CERAMIC), z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("soil_bed", 220, 24), *BARK), z=108))
        parts.append(s3d.at(s3d.material(s3d.cone("gnarled_trunk", 64, 260, d2=36), *BARK), z=130))
        parts.append(s3d.at(s3d.material(s3d.sphere("bloom_cloud_1", 220), *LEAF), x=-70, y=20, z=340))
        parts.append(s3d.at(s3d.material(s3d.sphere("bloom_cloud_2", 190), *LEAF), x=80, y=-30, z=410))
        parts.append(s3d.at(s3d.material(s3d.sphere("bloom_cloud_3", 160), *LEAF), x=10, y=40, z=480))
    return s3d.assembly("wf_jp_sakura_bonsai_planter", *parts)
