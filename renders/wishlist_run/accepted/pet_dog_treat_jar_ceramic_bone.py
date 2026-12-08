"""Cream ceramic dog treat canister with bone-shaped lid handle (145x145x220 mm)."""
import sand3d as s3d

CERAMIC = ("ceramic", "#F6F2E8")
OAK = ("oak", "#C6935A")
LID_OAK = ("oak", "#B58352")


def build():
    parts = []
    with s3d.facets(12):
        parts.append(s3d.material(s3d.cylinder("jar_body", 145, 175), *CERAMIC))
        parts.append(s3d.at(s3d.material(s3d.cylinder("lid_rim", 150, 18), *LID_OAK), z=175))
        parts.append(s3d.at(s3d.material(s3d.cylinder("lid_dome", 120, 12), *LID_OAK), z=193))
    # Bone-shaped oak relief badge on the front (-Y)
    parts.append(s3d.at(s3d.material(s3d.box("badge_shaft", 64, 12, 22), *OAK), y=-70, z=88))
    parts.append(s3d.at(s3d.material(s3d.box("badge_end_l", 24, 12, 34), *OAK), x=-32, y=-70, z=82))
    parts.append(s3d.at(s3d.material(s3d.box("badge_end_r", 24, 12, 34), *OAK), x=32, y=-70, z=82))
    return s3d.assembly("pet_dog_treat_jar_ceramic_bone", *parts)
