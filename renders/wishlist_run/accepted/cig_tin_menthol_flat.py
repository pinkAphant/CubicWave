"""Flat hinged menthol cigarette tin with embossed lid rim and brass clasp."""
import sand3d as s3d

WIDTH = 94
DEPTH = 72
HEIGHT = 22
WALL_T = 2
TIN = ("painted_metal", "#2e6e58")
BRASS = ("brass", "#c49c42")


def build():
    body = s3d.at(s3d.material(s3d.box("tin_body", WIDTH, DEPTH, 18), *TIN), z=0)
    body = s3d.shell(body, WALL_T, open="+Z")

    lid = s3d.at(s3d.material(s3d.box("tin_lid", WIDTH, DEPTH, 4), *TIN), z=18)
    lid = s3d.shell(lid, WALL_T, open="-Z")

    clasp = s3d.at(s3d.material(s3d.box("brass_clasp", 18, 6, 10), *BRASS), y=-DEPTH // 2 + 3, z=12)

    return s3d.assembly("cig_tin_menthol_flat", body, lid, clasp)
