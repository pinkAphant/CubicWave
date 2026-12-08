"""Gilded Paladin Aegis — 640x160x920 mm knightly shield with winged brass border and holy cross."""
import sand3d as s3d

CHROME = ("chrome", "#DCE4EC")
BRASS = ("brass", "#E2B44C")
HOLY = ("light", "#58C8FF")


def _shield_profile():
    return s3d.poly([
        (0, 460), (240, 380), (320, 200), (320, -60),
        (200, -300), (0, -460), (-200, -300), (-320, -60),
        (-320, 200), (-240, 380),
    ])


def build():
    parts = []
    with s3d.facets(8):
        body = s3d.extrude("aegis_body", _shield_profile(), 40)
        body = s3d.at(body, rx=90, y=20)
        parts.append(s3d.material(body, *CHROME))

        # recessed holy cross (proud of the body front face)
        cross_v = s3d.at(s3d.box("holy_cross_vertical", 90, 16, 560), y=-28, z=120)
        cross_h = s3d.at(s3d.box("holy_cross_horizontal", 340, 16, 90), y=-28, z=330)
        parts.append(s3d.material(cross_v, *HOLY))
        parts.append(s3d.material(cross_h, *HOLY))

        # winged brass border trim: side wings + top crest
        for sx in (-1, 1):
            wing = s3d.at(s3d.box(f"brass_wing_{sx}", 120, 24, 220),
                          x=sx * 260, y=-12, z=560, ry=sx * 18)
            parts.append(s3d.material(wing, *BRASS))
        crest = s3d.at(s3d.box("brass_top_crest", 200, 24, 60), y=-12, z=860)
        parts.append(s3d.material(crest, *BRASS))

        # brass border rim along the lower shield edge
        rim = s3d.at(s3d.box("brass_lower_rim", 400, 24, 40), y=-12, z=0)
        parts.append(s3d.material(rim, *BRASS))

    return s3d.assembly("rpg_shield_gilded_aegis", *parts)
