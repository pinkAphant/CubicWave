"""Pewter Tankard Mug Tree 380x380x640 mm seated at z=0."""
import sand3d as s3d

OAK = ("oak", "#6E482C")
CHROME = ("chrome", "#AEB8C2")


def build():
    parts = []
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("turn_base", 180, 28), *OAK), z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("spindle", 44, 590), *OAK), z=28))
        parts.append(s3d.at(s3d.material(s3d.sphere("spindle_top", 64), *OAK), z=600))
        for i in range(6):
            ang = i * 60
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"peg_{i}", 22, 120), *OAK), x=0, y=0, z=220 + i * 55, rz=ang, ry=65))
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"tankard_{i}", 72, 110), *CHROME), x=115, y=0, z=190 + i * 55, rz=ang))
    return s3d.assembly("tavern_pewter_tankard_tree", *parts)
