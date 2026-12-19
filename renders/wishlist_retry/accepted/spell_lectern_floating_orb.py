"""Arcane Orb Study Podium 720x620x1380 mm seated at z=0."""
import sand3d as s3d

MARBLE = ("marble", "#2C3040")
BRASS = ("brass", "#D8A84E")
ORB = ("light", "#58C8FF")


def build():
    parts = []
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("oct_plinth", 520, 80), *MARBLE), z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("oct_column", 260, 880), *MARBLE), z=80))
        parts.append(s3d.at(s3d.material(s3d.cylinder("oct_capital", 480, 70), *MARBLE), z=960))
    parts.append(s3d.at(s3d.material(s3d.box("book_rest", 560, 420, 40), *BRASS), z=1030, rx=18))
    parts.append(s3d.at(s3d.material(s3d.box("orb_bracket", 60, 60, 220), *BRASS), x=280, z=1030))
    with s3d.facets(10):
        parts.append(s3d.at(s3d.material(s3d.sphere("scrying_orb", 220), *ORB), x=280, z=1160))
    return s3d.assembly("spell_lectern_floating_orb", *parts)
