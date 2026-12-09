"""Arcane Orb Study Podium 720x620x1380 mm seated at z=0: dark marble octagonal column, brass sloped book rest, and side bracket cradling a glowing crystal scrying orb."""
import sand3d as s3d

MARBLE = ("marble", "#2C3040")
BRASS = ("brass", "#D8A84E")
ORB = ("light", "#58C8FF")


def build():
    parts = []
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("podium_foot", 520, 80), *MARBLE), z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("podium_column", 260, 920), *MARBLE), z=80))
        parts.append(s3d.at(s3d.material(s3d.cylinder("podium_capital", 420, 60), *MARBLE), z=1000))
    parts.append(s3d.at(s3d.material(s3d.box("book_rest", 560, 420, 40), *BRASS), z=1060, rx=-18))
    parts.append(s3d.at(s3d.material(s3d.box("book_lip", 560, 30, 50), *BRASS), y=-200, z=1040))
    parts.append(s3d.at(s3d.material(s3d.box("orb_bracket", 200, 60, 60), *BRASS), x=260, z=1120))
    with s3d.facets(10):
        parts.append(s3d.at(s3d.material(s3d.sphere("scrying_orb", 240), *ORB), x=260, z=1140))
    return s3d.assembly("spell_lectern_floating_orb", *parts)
