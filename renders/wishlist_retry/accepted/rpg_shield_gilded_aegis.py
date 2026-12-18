"""Gilded Paladin Aegis: 640x160x920 mm knightly shield with brass wings and holy cross."""
import sand3d as s3d

CHROME = ("chrome", "#DCE4EC")
BRASS = ("brass", "#E2B44C")
HOLY = ("light", "#58C8FF")


def build():
    parts = []
    # Shield body: 640 wide x 920 tall x 56 thick, bottom edge at z=0
    shield = s3d.at(s3d.material(s3d.box("aegis_body", 640, 56, 920), *CHROME), y=0, z=0)
    parts.append(shield)

    # Brass border trim frame (front & back)
    for side, sy in (("front", -34), ("back", 34)):
        trim_top = s3d.at(s3d.material(s3d.box(f"trim_top_{side}", 640, 12, 48), *BRASS), y=sy, z=872)
        trim_bot = s3d.at(s3d.material(s3d.box(f"trim_bot_{side}", 640, 12, 48), *BRASS), y=sy, z=0)
        trim_l = s3d.at(s3d.material(s3d.box(f"trim_l_{side}", 48, 12, 824), *BRASS), x=-296, y=sy, z=48)
        trim_r = s3d.at(s3d.material(s3d.box(f"trim_r_{side}", 48, 12, 824), *BRASS), x=296, y=sy, z=48)
        parts.extend([trim_top, trim_bot, trim_l, trim_r])

    # Winged brass border trim (stepped wing plates on left & right)
    with s3d.facets(8):
        for side, sx in (("left", -290), ("right", 290)):
            wing_1 = s3d.at(s3d.material(s3d.cylinder(f"wing_1_{side}", 120, 60), *BRASS), x=sx, y=0, z=560, rx=90)
            wing_2 = s3d.at(s3d.material(s3d.cylinder(f"wing_2_{side}", 80, 60), *BRASS), x=sx, y=0, z=680, rx=90)
            parts.extend([wing_1, wing_2])

    # Recessed holy cross (front)
    cross_v = s3d.at(s3d.material(s3d.box("holy_cross_v", 84, 20, 480), *HOLY), y=-38, z=260)
    cross_h = s3d.at(s3d.material(s3d.box("holy_cross_h", 320, 20, 84), *HOLY), y=-38, z=520)
    parts.extend([cross_v, cross_h])

    return s3d.assembly("rpg_shield_gilded_aegis", *parts)
