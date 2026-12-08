"""Slim hinged mint tin with an inset chrome vanity mirror."""
import sand3d as s3d

WIDTH = 64
DEPTH = 48
HEIGHT = 16
DARK = ("painted_metal", "#2E323A")
CHROME = ("chrome", "#E4E8EC")


def build():
    outer = s3d.box("mint_tin_lower_shell", 64, 48, 8)
    cavity = s3d.at(s3d.box("mint_storage_cavity", 44, 28, 8), z=8)
    base = s3d.at(s3d.material(s3d.cut(outer, cavity), *DARK), z=0)
    lid_front = s3d.at(s3d.material(s3d.box("mirror_lid_front_rail", 64, 10, 8), *DARK), y=-19, z=8)
    lid_back = s3d.at(s3d.material(s3d.box("mirror_lid_back_rail", 64, 10, 8), *DARK), y=19, z=8)
    lid_left = s3d.at(s3d.material(s3d.box("mirror_lid_left_rail", 10, 28, 8), *DARK), x=-27, z=8)
    lid_right = s3d.at(s3d.material(s3d.box("mirror_lid_right_rail", 10, 28, 8), *DARK), x=27, z=8)
    mirror = s3d.at(s3d.material(s3d.box("vanity_mirror_pane_glass", 44, 28, 2), *CHROME), z=14)
    lid_group = s3d.group("mirror_lid_group", lid_front, lid_back, lid_left, lid_right, mirror)
    s3d.joint("mint_mirror_hinge", lid_group, on=s3d.bbox(base, "+Y+Z"), kind="revolute", axis="X", range=(0, 110))
    return s3d.assembly("mint_tin_mirror_pocket", base, lid_group)
