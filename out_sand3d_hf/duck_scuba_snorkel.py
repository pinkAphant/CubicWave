"""Scuba rubber duck with blue goggles, orange snorkel, and twin air tanks."""
import sand3d as s3d

WIDTH, DEPTH, HEIGHT = 94, 112, 104
YELLOW = ("rubber", "#F5D028")
ORANGE = ("rubber", "#F07822")
BLACK = ("plastic", "#252A30")
GLASS = ("glass", "#9AE6FF")
SNORKEL = ("plastic", "#E05A24")
TANK = ("painted_metal", "#B8C7CF")


def build():
    parts = []
    with s3d.facets(8):
        body = s3d.loft("plump_oval_body", s3d.at(s3d.ellipse(70, 78), y=8, z=0), s3d.at(s3d.ellipse(92, 94), y=8, z=24), s3d.at(s3d.ellipse(66, 70), y=2, z=58))
        head = s3d.loft("round_head", s3d.at(s3d.circle(38), y=-18, z=42), s3d.at(s3d.circle(56), y=-18, z=66), s3d.at(s3d.circle(20), y=-18, z=96))
        parts.extend([s3d.material(body, *YELLOW), s3d.material(head, *YELLOW)])
        for x in (-14, 14):
            parts.append(s3d.at(s3d.material(s3d.cylinder("mini_air_tank", 20, 52), *TANK), x=x, y=40, z=28))
            parts.append(s3d.at(s3d.material(s3d.cylinder("air_tank_valve", 10, 10), *BLACK), x=x, y=40, z=80))
    with s3d.facets(8):
        for side in (-1, 1):
            parts.append(s3d.at(s3d.material(s3d.cylinder("blue_diving_goggle", 24, 10), *GLASS), x=side * 15, y=-47, z=68, rx=90))
        parts.append(s3d.at(s3d.material(s3d.cylinder("orange_snorkel_upright", 10, 36), *SNORKEL), x=37, y=-21, z=68))
    parts.append(s3d.at(s3d.material(s3d.box("flat_orange_bill", 36, 24, 10), *ORANGE), y=-43, z=60))
    parts.append(s3d.at(s3d.material(s3d.box("goggle_black_strap", 58, 10, 14), *BLACK), y=-40, z=70))
    for side in (-1, 1):
        parts.append(s3d.at(s3d.material(s3d.box("sculpted_wing", 10, 42, 24), *YELLOW), x=side * 39, y=9, z=25, ry=side * -18))
    parts.append(s3d.at(s3d.material(s3d.box("snorkel_mouthpiece", 22, 10, 10), *SNORKEL), x=30, y=-30, z=62))
    return s3d.assembly("duck_scuba_snorkel", *parts)
