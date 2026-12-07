"""Corner L-shaped turquoise vinyl retro diner banquette (1740x1740x1080mm)."""
import sand3d as s3d

VINYL = ("leather", "#2E8A98")
TOP = ("glossy_plastic", "#E8E4D4")
CHROME = ("chrome", "#D2D8DE")
DARK = ("steel", "#26282C")
LAMP = ("light", "#FFE296")


def build():
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box("bench_back_base", 1740, 520, 380), *DARK), y=610, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("bench_side_base", 520, 1220, 380), *DARK), x=-610, y=-260, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("seat_back", 1720, 500, 110), *VINYL), y=610, z=380))
    parts.append(s3d.at(s3d.material(s3d.box("seat_side", 500, 1220, 110), *VINYL), x=-610, y=-260, z=380))
    parts.append(s3d.at(s3d.material(s3d.box("backrest_rear", 1740, 120, 620), *VINYL), y=810, z=440))
    parts.append(s3d.at(s3d.material(s3d.box("backrest_left", 120, 1740, 620), *VINYL), x=-810, z=440))
    with s3d.facets(10):
        parts.append(s3d.at(s3d.material(s3d.cylinder("corner_tbl_base", 420, 36), *CHROME), x=180, y=-180, z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("corner_tbl_post", 90, 704), *CHROME), x=180, y=-180, z=36))
    parts.append(s3d.at(s3d.material(s3d.box("corner_tbl_top", 920, 920, 48), *TOP), x=180, y=-180, z=740))
    return s3d.assembly("diner_booth_corner_l", *parts)
