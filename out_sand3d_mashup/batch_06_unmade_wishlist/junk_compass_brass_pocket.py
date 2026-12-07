"""Hinged antique brass pocket compass with glass bezel and red north needle (66x66x22 mm)."""
import sand3d as s3d

BRASS = ("brass", "#D9AC3C")
DIAL = ("ceramic", "#F6F2E8")
RED = ("painted_metal", "#D42626")
GLASS = ("glass", "#E6F4FA")


def build():
    parts = []
    with s3d.facets(12):
        parts.append(s3d.material(s3d.cylinder("compass_case", 64, 18), *BRASS))
        parts.append(s3d.at(s3d.material(s3d.cylinder("compass_face", 52, 3), *DIAL), z=15))
        parts.append(s3d.at(s3d.material(s3d.torus("compass_bezel", 60, 5), *BRASS), z=16))
        parts.append(s3d.at(s3d.material(s3d.cylinder("compass_glass", 54, 2), *GLASS), z=19))
        parts.append(s3d.at(s3d.material(s3d.torus("compass_ring", 16, 4), *BRASS), y=38, z=8))
    parts.append(s3d.at(s3d.material(s3d.box("needle_n", 4, 24, 2), *RED), y=8, z=18))
    return s3d.assembly("junk_compass_brass_pocket", *parts)
