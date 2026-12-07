"""City pigeon pitched nose-down pecking sidewalk crumbs at z=0 (140x330x185mm)."""
import sand3d as s3d

GREY = ("fabric", "#7A8494")
CHARCOAL = ("velvet", "#3E444E")
TEAL = ("glossy_plastic", "#1F7A72")
RED = ("plastic", "#B0483E")
BEAK = ("plastic", "#5A5E66")


def build():
    parts = []
    with s3d.facets(8):
        for sx in (-1, 1):
            parts.append(s3d.at(s3d.material(s3d.box(f"foot_{sx}", 34, 48, 10), *RED), x=sx * 26, y=25, z=0))
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"leg_{sx}", 18, 55), *RED), x=sx * 26, y=20, z=4))
            parts.append(s3d.at(s3d.material(s3d.box(f"wing_{sx}", 13, 100, 45), *CHARCOAL), x=sx * 63.5, y=-25, z=115))
            parts.append(s3d.at(s3d.material(s3d.box(f"eye_{sx}", 10, 10, 10), *CHARCOAL), x=sx * 20, y=88, z=52))
        body = s3d.at(s3d.material(s3d.cylinder("plump_body", 118, 90), *GREY), y=-30, z=95)
        chest = s3d.at(s3d.material(s3d.cylinder("lowered_chest", 95, 70), *GREY), y=25, z=55)
        head = s3d.at(s3d.material(s3d.cylinder("lowered_head", 58, 52), *GREY), x=-26, y=62, z=40, ry=90)
        beak = s3d.at(s3d.material(s3d.cone("pecking_beak", 16, 46), *BEAK), x=14, y=88, z=50, rx=-155)
        tail = s3d.at(s3d.material(s3d.box("up_angled_tail", 62, 150, 11), *CHARCOAL), y=-148, z=150, rx=20)
        collar = s3d.at(s3d.material(s3d.box("teal_neck_band", 64, 64, 16), *TEAL), y=30, z=100)
    parts += [body, chest, head, beak, tail, collar]
    return s3d.assembly("wild_pigeon_pecking", *parts)
