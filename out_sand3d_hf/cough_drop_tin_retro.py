"""Rounded vintage apothecary cough-drop tin with a brass snap lid."""
import sand3d as s3d

WIDTH = 92
DEPTH = 72
HEIGHT = 28
BROWN = ("painted_metal", "#4A3A32")
GOLD = ("brass", "#C99A3E")


def build():
    profile = s3d.poly([(-36, -36), (36, -36), (46, -26), (46, 26), (36, 36), (-36, 36), (-46, 26), (-46, -26)])
    body = s3d.at(s3d.material(s3d.extrude("apothecary_tin_body", profile, 18), *BROWN), z=0)
    lid = s3d.at(s3d.material(s3d.extrude("rounded_brass_snap_lid", profile, 10), *GOLD), z=18)
    return s3d.assembly("cough_drop_tin_retro", body, lid)
