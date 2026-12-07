"""Brimhaven tropical teak lectern with bamboo scroll rack (740x580x1260mm)."""
import sand3d as s3d

WOOD_MAT = ('oak', '#8C5D34')
TRIM_MAT = ('pine', '#B89356')
PAGE_MAT = ('fabric', '#EDE1C4')
GLOW_MAT = ('light', '#FFAA33')


def build():
    parts = []
    for i, (sx, sy) in enumerate(((-1, -1), (1, -1), (-1, 1), (1, 1))):
        leg = s3d.at(s3d.box("lectern_leg_%d" % i, 64, 64, 1040), x=sx * 280, y=sy * 210, z=0)
        parts.append(s3d.material(leg, *WOOD_MAT))
    shelf = s3d.at(s3d.box("lower_shelf", 580, 440, 34), z=340)
    parts.append(s3d.material(shelf, *TRIM_MAT))
    # Angled reading desk with book-stop lip
    desk = s3d.at(s3d.chamfer(s3d.box("reading_desk", 740, 580, 46), 8), z=1040, rx=-22)
    lip = s3d.at(s3d.box("book_stop_lip", 700, 34, 48), y=-260, z=970, rx=-22)
    parts.extend([s3d.material(desk, *WOOD_MAT), s3d.material(lip, *TRIM_MAT)])
    # Open spellbook resting on reading desk
    cover = s3d.at(s3d.box("book_cover", 440, 310, 22), z=1076, rx=-22)
    page_l = s3d.at(s3d.box("book_page_l", 196, 286, 26), x=-104, z=1092, rx=-22, ry=6)
    page_r = s3d.at(s3d.box("book_page_r", 196, 286, 26), x=104, z=1092, rx=-22, ry=-6)
    parts.extend([s3d.material(cover, *TRIM_MAT), s3d.material(page_l, *PAGE_MAT), s3d.material(page_r, *PAGE_MAT)])
    sigil = s3d.at(s3d.box("lectern_front_sigil", 110, 20, 160), y=-96, z=600)
    parts.append(s3d.material(sigil, *GLOW_MAT))
    return s3d.assembly("lectern_brimhaven_tome", *parts)
