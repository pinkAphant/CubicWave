"""Checkered-trim chrome milkshake bar with twin swivel stools (1680x1120x1040mm)."""
import sand3d as s3d

VINYL = ("leather", "#C9325A")
TOP = ("glossy_plastic", "#ECE8DC")
CHROME = ("chrome", "#D2D8DE")
DARK = ("steel", "#26282C")
LAMP = ("light", "#FFE296")


def build():
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box("counter_body", 1680, 560, 1000), *VINYL), y=220, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("counter_top", 1720, 660, 56), *TOP), y=180, z=1000))
    parts.append(s3d.at(s3d.material(s3d.box("foot_rail", 1600, 36, 36), *CHROME), y=-120, z=180))
    with s3d.facets(10):
        parts.append(s3d.at(s3d.material(s3d.cylinder("stool_base_1", 300, 32), *CHROME), x=-560, y=-340, z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("stool_post_1", 56, 660), *CHROME), x=-560, y=-340, z=32))
        parts.append(s3d.at(s3d.material(s3d.cylinder("stool_seat_1", 340, 96), *VINYL), x=-560, y=-340, z=692))
        parts.append(s3d.at(s3d.material(s3d.cylinder("stool_base_2", 300, 32), *CHROME), x=0, y=-340, z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("stool_post_2", 56, 660), *CHROME), x=0, y=-340, z=32))
        parts.append(s3d.at(s3d.material(s3d.cylinder("stool_seat_2", 340, 96), *VINYL), x=0, y=-340, z=692))
        parts.append(s3d.at(s3d.material(s3d.cylinder("stool_base_3", 300, 32), *CHROME), x=560, y=-340, z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("stool_post_3", 56, 660), *CHROME), x=560, y=-340, z=32))
        parts.append(s3d.at(s3d.material(s3d.cylinder("stool_seat_3", 340, 96), *VINYL), x=560, y=-340, z=692))
    return s3d.assembly("diner_booth_milkshake_bar", *parts)
