"""Wheeled taiko drum parade cart with lantern arch."""
import sand3d as s3d

WOOD = ("oak", "#8C5228")
RED = ("painted_metal", "#A61C1C")
GOLD = ("brass", "#D8A84E")
STEEL = ("steel", "#343A40")
LANTERN = ("light", "#FFB84D")


def build():
    parts = []
    with s3d.facets(12):
        for sx in (-1, 1):
            for sy in (-1, 1):
                parts.append(s3d.at(s3d.material(s3d.cylinder(f"wheel_{sx}_{sy}", 420, 80), *STEEL), x=sx * 960, y=sy * 470, z=210, rx=90))
    parts.append(s3d.at(s3d.material(s3d.box("chassis", 2200, 1100, 120), *RED), z=240))
    parts.append(s3d.at(s3d.material(s3d.box("drum_stand", 620, 620, 480), *WOOD), z=360))
    with s3d.facets(12):
        parts.append(s3d.at(s3d.material(s3d.cylinder("taiko_drum", 1100, 620), *WOOD), z=840, rx=90))
        parts.append(s3d.at(s3d.material(s3d.cylinder("drum_head_l", 1100, 40), *GOLD), x=-330, z=840, rx=90))
        parts.append(s3d.at(s3d.material(s3d.cylinder("drum_head_r", 1100, 40), *GOLD), x=290, z=840, rx=90))
    parts.append(s3d.at(s3d.material(s3d.box("arch_post_l", 100, 100, 900), *RED), x=-900, z=360))
    parts.append(s3d.at(s3d.material(s3d.box("arch_post_r", 100, 100, 900), *RED), x=900, z=360))
    parts.append(s3d.at(s3d.material(s3d.box("arch_beam", 2000, 120, 120), *RED), z=1260))
    parts.append(s3d.at(s3d.material(s3d.box("lantern", 220, 220, 280), *LANTERN), z=1380))
    return s3d.assembly("wf_jp_taiko_parade_cart", *parts)
