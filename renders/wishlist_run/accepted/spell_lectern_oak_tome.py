"""Carved Oak Grimoire Lectern 680x560x1280 mm seated at z=0."""
import sand3d as s3d

OAK = ("oak", "#6E482C")
FABRIC = ("fabric", "#E8DEC8")
BRASS = ("brass", "#D8A84E")


def build():
    parts = []
    # Stepped oak pedestal base (680 x 560 x 120)
    step1 = s3d.at(s3d.material(s3d.box("lectern_base_step_1", 680, 560, 60), *OAK), z=0)
    step2 = s3d.at(s3d.material(s3d.box("lectern_base_step_2", 520, 420, 60), *OAK), z=60)
    parts.extend([step1, step2])

    # Turned central column (z=120..920)
    with s3d.facets(8):
        col_bot = s3d.at(s3d.material(s3d.cylinder("lectern_col_base", 220, 60), *OAK), z=120)
        col_shaft = s3d.at(s3d.material(s3d.cylinder("lectern_col_shaft", 140, 740), *OAK), z=180)
        col_cap = s3d.at(s3d.material(s3d.cylinder("lectern_col_cap", 240, 60), *OAK), z=920)
        parts.extend([col_bot, col_shaft, col_cap])

    # Sloped reading desk (z=980..1120)
    desk = s3d.at(s3d.material(s3d.box("lectern_reading_desk", 620, 480, 40), *OAK), z=980, rx=-18)
    lip = s3d.at(s3d.material(s3d.box("lectern_book_lip", 620, 30, 44), *OAK), y=-220, z=940)
    parts.extend([desk, lip])

    # Open spellbook resting on reading desk
    cover = s3d.at(s3d.material(s3d.box("spellbook_cover", 420, 300, 20), *OAK), z=1010, rx=-18)
    page_l = s3d.at(s3d.material(s3d.box("spellbook_page_left", 180, 270, 30), *FABRIC), x=-95, z=1025, rx=-18)
    page_r = s3d.at(s3d.material(s3d.box("spellbook_page_right", 180, 270, 30), *FABRIC), x=95, z=1025, rx=-18)
    clasp = s3d.at(s3d.material(s3d.box("spellbook_brass_clasp", 30, 60, 40), *BRASS), x=200, z=1015, rx=-18)
    parts.extend([cover, page_l, page_r, clasp])

    return s3d.assembly("spell_lectern_oak_tome", *parts)
