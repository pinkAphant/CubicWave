"""Brass Eagle-Wing Temple Lectern 760x580x1320 mm seated at z=0."""
import sand3d as s3d

BRASS = ("brass", "#D8A84E")
LEATHER = ("leather", "#7A1C1C")
PAGE = ("fabric", "#F2E8D0")


def build():
    parts = []
    with s3d.facets(10):
        parts.append(s3d.material(s3d.box("lectern_base_1", 580, 480, 60), *BRASS))
        parts.append(s3d.material(s3d.box("lectern_base_2", 440, 360, 60), *BRASS))
        parts.append(s3d.at(s3d.material(s3d.cylinder("lectern_post", 110, 820), *BRASS), z=120))
        parts.append(s3d.at(s3d.material(s3d.cylinder("lectern_collar", 160, 40), *BRASS), z=940))
        parts.append(s3d.at(s3d.material(s3d.box("lectern_book_cover", 520, 380, 40), *LEATHER), z=980))
        parts.append(s3d.at(s3d.material(s3d.box("lectern_book_pages", 480, 340, 60), *PAGE), z=1020))
        parts.append(s3d.at(s3d.material(s3d.box("lectern_wing_l", 120, 320, 220), *BRASS), x=-320, z=1040))
        parts.append(s3d.at(s3d.material(s3d.box("lectern_wing_r", 120, 320, 220), *BRASS), x=320, z=1040))
    return s3d.assembly("spell_lectern_eagle_wing", *parts)
