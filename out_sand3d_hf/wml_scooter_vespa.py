"""Playful Melon-Scoot retro motor scooter with rind-green body shell, crimson leather saddle, chrome handlebars, and glowing headlight."""
import sand3d as s3d

RIND_DARK = ("painted_metal", "#1F5E2E")
RIND_LIGHT = ("painted_metal", "#7BC45A")
FLESH_RED = ("leather", "#E83B4E")
CHROME = ("chrome", "#C8CFD6")
RUBBER = ("rubber", "#2A2D30")
LIGHT = ("light", "#FFF0C8")


def build():
    parts = []
    with s3d.facets(12):
        tire_f = s3d.at(s3d.material(s3d.tube("front_rubber_tire", 340, 200, 76), *RUBBER), x=-38, y=-460, z=170, ry=90)
        rim_f = s3d.at(s3d.material(s3d.cylinder("front_wheel_rim", 200, 60), *CHROME), x=-30, y=-460, z=170, ry=90)
        tire_r = s3d.at(s3d.material(s3d.tube("rear_rubber_tire", 340, 200, 84), *RUBBER), x=-42, y=420, z=170, ry=90)
        rim_r = s3d.at(s3d.material(s3d.cylinder("rear_wheel_rim", 200, 68), *CHROME), x=-34, y=420, z=170, ry=90)
        parts.extend([tire_f, rim_f, tire_r, rim_r])

    fork_f = s3d.at(s3d.material(s3d.box("front_fork_column", 56, 56, 720), *CHROME), x=0, y=-440, z=170, rx=14)
    floorboard = s3d.at(s3d.material(s3d.box("scooter_floorboard", 320, 620, 44), *RIND_DARK), x=0, y=-80, z=210)
    legshield = s3d.at(s3d.material(s3d.box("front_legshield", 340, 80, 560), *RIND_LIGHT), x=0, y=-360, z=254, rx=14)
    rear_cowling = s3d.at(s3d.material(s3d.box("rear_melon_cowling", 360, 540, 320), *RIND_DARK), x=0, y=310, z=254)
    parts.extend([fork_f, floorboard, legshield, rear_cowling])

    saddle = s3d.at(s3d.material(s3d.box("crimson_leather_saddle", 260, 420, 90), *FLESH_RED), x=0, y=260, z=574)
    luggage_rack = s3d.at(s3d.material(s3d.box("rear_chrome_rack", 220, 160, 24), *CHROME), x=0, y=540, z=566)
    stem = s3d.at(s3d.material(s3d.box("handlebar_stem", 56, 240, 90), *CHROME), x=0, y=-380, z=780)
    handlebar = s3d.at(s3d.material(s3d.box("chrome_handlebars", 580, 44, 36), *CHROME), x=0, y=-350, z=860)
    parts.extend([saddle, luggage_rack, stem, handlebar])

    for side, gx in [("left", -250), ("right", 250)]:
        parts.append(s3d.at(s3d.material(s3d.box(f"handle_grip_{side}", 110, 48, 42), *RUBBER), x=gx, y=-350, z=857))

    with s3d.facets(12):
        headlight_cup = s3d.at(s3d.material(s3d.cylinder("headlight_housing", 116, 70), *RIND_DARK), x=0, y=-410, z=820, rx=90)
        headlight_lens = s3d.at(s3d.material(s3d.cylinder("headlight_lamp", 96, 20), *LIGHT), x=0, y=-455, z=820, rx=90)
        parts.extend([headlight_cup, headlight_lens])

    return s3d.assembly("wml_scooter_vespa", *parts)
