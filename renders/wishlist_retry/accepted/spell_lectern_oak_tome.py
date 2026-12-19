"""Carved Oak Grimoire Lectern 680x560x1280 mm seated at z=0."""
import sand3d as s3d

OAK = ("oak", "#6E482C")
FABRIC = ("fabric", "#E8DEC8")
BRASS = ("brass", "#D8A84E")


def build():
    parts = []
    # Stepped oak pedestal base (680 x 560 x 120)
    parts.append(s3d.at(s3d.material(s3d.box("lectern_base_1", 680, 560, 60), *OAK), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("lectern_base_2", 520, 420, 60), *OAK), z=60))
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("lectern_column", 120, 820), *OAK), z=120))
        parts.append(s3d.at(s3d.material(s3d.cylinder("lectern_collar", 180, 40), *OAK), z=940))
    # Sloped reading desk (620 x 460 x 60)
    parts.append(s3d.at(s3d.material(s3d.box("reading_desk", 620, 460, 60), *OAK), z=980, rx=-14))
    # Open spellbook resting on reading desk
    parts.append(s3d.at(s3d.material(s3d.box("book_cover", 420, 300, 24), *OAK), z=1030, rx=-14))
    parts.append(s3d.at(s3d.material(s3d.box("spellbook_left", 180, 280, 36), *FABRIC), x=-96, z=1048, rx=-14))
    parts.append(s3d.at(s3d.material(s3d.box("spellbook_right", 180, 280, 36), *FABRIC), x=96, z=1048, rx=-14))
    parts.append(s3d.at(s3d.material(s3d.box("book_clasp_l", 24, 40, 24), *BRASS), x=-210, z=1040))
    parts.append(s3d.at(s3d.material(s3d.box("book_clasp_r", 24, 40, 24), *BRASS), x=210, z=1040))
    return s3d.assembly("spell_lectern_oak_tome", *parts)
