"""Teak Demon spell lectern with horned iron desk brackets (760x600x1320mm)."""
import sand3d as s3d

WOOD_MAT = ('walnut', '#613C24')
TRIM_MAT = ('steel', '#2E3036')
PAGE_MAT = ('fabric', '#E6D5B8')
GLOW_MAT = ('light', '#FF4C2B')


def build():
    parts = []
    for i, (sx, sy) in enumerate(((-1, -1), (1, -1), (-1, 1), (1, 1))):
        leg = s3d.at(s3d.box("lectern_leg_%d" % i, 64, 64, 1100), x=sx * 290, y=sy * 220, z=0)
        parts.append(s3d.material(leg, *WOOD_MAT))
    shelf = s3d.at(s3d.box("lower_shelf", 600, 460, 34), z=340)
    parts.append(s3d.material(shelf, *TRIM_MAT))
    # Angled reading desk with book-stop lip
    desk = s3d.at(s3d.chamfer(s3d.box("reading_desk", 760, 600, 46), 8), z=1100, rx=-22)
    lip = s3d.at(s3d.box("book_stop_lip", 720, 34, 48), y=-270, z=1030, rx=-22)
    parts.extend([s3d.material(desk, *WOOD_MAT), s3d.material(lip, *TRIM_MAT)])
    # Open spellbook resting on reading desk
    cover = s3d.at(s3d.box("book_cover", 440, 310, 22), z=1136, rx=-22)
    page_l = s3d.at(s3d.box("book_page_l", 196, 286, 26), x=-104, z=1152, rx=-22, ry=6)
    page_r = s3d.at(s3d.box("book_page_r", 196, 286, 26), x=104, z=1152, rx=-22, ry=-6)
    parts.extend([s3d.material(cover, *TRIM_MAT), s3d.material(page_l, *PAGE_MAT), s3d.material(page_r, *PAGE_MAT)])
    sigil = s3d.at(s3d.box("lectern_front_sigil", 110, 20, 160), y=-96, z=630)
    parts.append(s3d.material(sigil, *GLOW_MAT))
    return s3d.assembly("lectern_teak_demon", *parts)
