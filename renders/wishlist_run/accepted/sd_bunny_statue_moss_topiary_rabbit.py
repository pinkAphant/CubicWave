"""Manicured moss-topiary Easter bunny seated in a terracotta urn at z=0."""
import sand3d as s3d

WIDTH, DEPTH, HEIGHT = 380, 440, 860
TERRACOTTA = ("ceramic", "#EAE4D8")
MOSS = ("moss", "#4E8434")
BOW = ("fabric", "#F4A8C8")


def build():
    parts = []
    with s3d.facets(10):
        parts.append(s3d.at(s3d.material(s3d.cylinder("urn_foot", 240, 40), *TERRACOTTA), z=0))
        parts.append(s3d.at(s3d.material(s3d.cone("urn_belly", 180, 220, d2=320), *TERRACOTTA), z=40))
        parts.append(s3d.at(s3d.material(s3d.cylinder("urn_rim", 340, 40), *TERRACOTTA), z=260))
        parts.append(s3d.at(s3d.material(s3d.sphere("moss_body", 280), *MOSS), z=300))
        parts.append(s3d.at(s3d.material(s3d.sphere("moss_head", 200), *MOSS), y=-20, z=520))
        parts.append(s3d.at(s3d.material(s3d.cylinder("moss_ear_l", 60, 220), *MOSS), x=-55, y=10, z=640))
        parts.append(s3d.at(s3d.material(s3d.cylinder("moss_ear_r", 60, 220), *MOSS), x=55, y=10, z=640))
        parts.append(s3d.at(s3d.material(s3d.sphere("moss_tail", 100), *MOSS), y=170, z=340))
        parts.append(s3d.at(s3d.material(s3d.box("gingham_bow_l", 70, 24, 50), *BOW), x=-35, y=-110, z=540))
        parts.append(s3d.at(s3d.material(s3d.box("gingham_bow_r", 70, 24, 50), *BOW), x=35, y=-110, z=540))
    return s3d.assembly("sd_bunny_statue_moss_topiary_rabbit", *parts)
