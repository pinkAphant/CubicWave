"""Plump blunt-faceted city street pigeon standing upright at z=0 (140x310x240mm)."""
import sand3d as s3d

GREY = ("fabric", "#7E8898")
CHARCOAL = ("velvet", "#3C424C")
TEAL = ("glossy_plastic", "#1E7A70")
RED = ("plastic", "#B5524A")
BEAK = ("plastic", "#6A6E76")
EYE = ("glossy_plastic", "#D89028")


def build():
    parts = []
    with s3d.facets(8):
        for sx in (-1, 1):
            parts.append(s3d.at(s3d.material(s3d.box(f"splayed_foot_{sx}", 40, 55, 10), *RED), x=sx * 28, y=0, z=0))
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"leg_{sx}", 20, 82), *RED), x=sx * 28, y=0, z=4))
            parts.append(s3d.at(s3d.material(s3d.box(f"wing_{sx}", 14, 110, 48), *GREY), x=sx * 63, y=0, z=130))
            parts.append(s3d.at(s3d.material(s3d.box(f"wing_bar_{sx}", 12, 65, 10), *CHARCOAL), x=sx * 63, y=-10, z=175))
            parts.append(s3d.at(s3d.material(s3d.box(f"eye_{sx}", 10, 10, 10), *EYE), x=sx * 20, y=74, z=222))
        body = s3d.at(s3d.material(s3d.cylinder("breasted_body", 128, 140), *GREY), y=5, z=75)
        collar = s3d.at(s3d.material(s3d.box("iridescent_collar", 72, 72, 14), *TEAL), y=40, z=186)
        head = s3d.at(s3d.material(s3d.cylinder("blocky_head", 70, 55), *GREY), y=48, z=185)
        beak = s3d.at(s3d.material(s3d.cone("short_beak", 16, 36), *BEAK), y=79, z=215, rx=-90)
        tail = s3d.at(s3d.material(s3d.box("sloped_tail", 64, 140, 12), *GREY), y=-125, z=140, rx=-12)
    parts += [body, collar, head, beak, tail]
    return s3d.assembly("wild_pigeon_standing", *parts)
