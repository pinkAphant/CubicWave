"""Illuminated wire-frame lawn sleigh and prancing reindeer seated at z=0."""
import sand3d as s3d

BRASS = ("brass", "#D4A843")
LED = ("light", "#FFE45E")


def build():
    parts = []
    # Sleigh runners and wire-frame body at rear (y=+220)
    for sx in (-180, 180):
        parts.append(s3d.at(s3d.material(s3d.box(f"sleigh_runner_{sx}", 24, 420, 24), *BRASS), x=sx, y=220, z=0))
        parts.append(s3d.at(s3d.material(s3d.box(f"sleigh_strut_f_{sx}", 20, 20, 220), *BRASS), x=sx, y=80, z=24))
        parts.append(s3d.at(s3d.material(s3d.box(f"sleigh_strut_b_{sx}", 20, 20, 220), *BRASS), x=sx, y=360, z=24))
    parts.append(s3d.at(s3d.material(s3d.box("sleigh_floor", 380, 320, 24), *BRASS), y=220, z=220))
    parts.append(s3d.at(s3d.material(s3d.box("sleigh_back", 380, 24, 260), *BRASS), y=368, z=244))
    for sx in (-178, 178):
        parts.append(s3d.at(s3d.material(s3d.box(f"sleigh_side_{sx}", 24, 280, 140), *BRASS), x=sx, y=220, z=244))

    # Prancing wire-frame reindeer at front (y=-320)
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("deer_barrel", 140, 340), *BRASS), y=-150, z=480, rx=-90))
        parts.append(s3d.at(s3d.material(s3d.cylinder("deer_neck", 72, 260), *BRASS), y=-440, z=520, rx=24))
        parts.append(s3d.at(s3d.material(s3d.sphere("deer_head", 110), *BRASS), y=-520, z=740))
        parts.append(s3d.at(s3d.material(s3d.cylinder("deer_snout", 56, 110), *BRASS), y=-540, z=740, rx=90))
        for sx in (-48, 48):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"deer_leg_f_{sx}", 24, 420), *BRASS), x=sx, y=-420, z=80, rx=-18))
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"deer_leg_b_{sx}", 24, 440), *BRASS), x=sx, y=-200, z=60, rx=22))
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"antler_{sx}", 16, 180), *BRASS), x=sx, y=-500, z=780, ry=sx // 4))

    # LED rope reins connecting sleigh front to reindeer harness
    parts.append(s3d.at(s3d.material(s3d.box("reindeer_harness", 160, 24, 24), *LED), y=-380, z=520))
    parts.append(s3d.at(s3d.material(s3d.box("reindeer_harness_v", 24, 24, 180), *LED), y=-380, z=520))
    for sx in (-120, 120):
        parts.append(s3d.at(s3d.material(s3d.box(f"led_rein_{sx}", 16, 260, 16), *LED), x=sx, y=-40, z=480))

    return s3d.assembly("xmas_sleigh_reindeer_lawn_wire", *parts)
