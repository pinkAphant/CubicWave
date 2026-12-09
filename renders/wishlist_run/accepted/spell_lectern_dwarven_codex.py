"""Dwarven Brass Codex Stand 780x620x1260 mm seated at z=0: blocky `rock` (#585c62) base, riveted `brass` (#c89844) gear-tilting mechanism, and heavy `steel` (#383e46) hinged metal-plate codex (`s3d.facets(8)`)."""
import sand3d as s3d

ROCK = ("rock", "#585C62")
BRASS = ("brass", "#C89844")
STEEL = ("steel", "#383E46")
PAGE = ("fabric", "#D8C8A8")


def build():
    parts = []
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.box("rock_plinth", 620, 520, 120), *ROCK), z=0))
        parts.append(s3d.at(s3d.material(s3d.box("rock_pedestal", 340, 300, 760), *ROCK), z=120))
        parts.append(s3d.at(s3d.material(s3d.box("gear_housing", 420, 340, 220), *BRASS), z=880))
        parts.append(s3d.at(s3d.material(s3d.cylinder("tilt_gear", 260, 60), *BRASS), x=230, z=990, ry=90))
        parts.append(s3d.at(s3d.material(s3d.box("codex_cover", 560, 420, 40), *STEEL), z=1100, rx=-18))
        parts.append(s3d.at(s3d.material(s3d.box("codex_pages", 520, 380, 80), *PAGE), z=1140, rx=-18))
    return s3d.assembly("spell_lectern_dwarven_codex", *parts)
