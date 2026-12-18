"""Pleated blue participation rosette on an oak easel, 98 x 52 x 165 mm."""
import sand3d as s3d

BLUE = ("fabric", "#3878C8")
OAK = ("oak", "#9A6E40")


def build():
    parts = []
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("easel_base", 52, 12), *OAK), z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("easel_stem", 12, 105), *OAK), z=12))
        parts.append(s3d.at(s3d.material(s3d.cylinder("rosette_disc", 98, 12), *BLUE), y=-6, z=115, rx=90))
        parts.append(s3d.at(s3d.material(s3d.cylinder("rosette_center", 58, 16), *BLUE), y=-18, z=135, rx=90))
    for sx in (-1, 1):
        parts.append(s3d.at(s3d.material(s3d.box(f"ribbon_{sx}", 20, 10, 55), *BLUE), x=sx * 20, y=-12, z=60))
    return s3d.assembly("participation_rosette_stand", *parts)
