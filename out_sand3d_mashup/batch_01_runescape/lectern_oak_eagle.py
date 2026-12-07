"""Oak Eagle spell lectern with open parchment grimoire (720x580x1280mm)."""
import sand3d as s3d

WOOD_MAT = ('oak', '#7D5632')
TRIM_MAT = ('brass', '#D6AF4A')
PAGE_MAT = ('fabric', '#EFE5CE')
GLOW_MAT = ('light', '#FFCC55')


def build():
    parts = []
    base1 = s3d.chamfer(s3d.box("lectern_base_1", 561, 475, 90), 12)
    base2 = s3d.at(s3d.chamfer(s3d.box("lectern_base_2", 403, 348, 70), 10), z=90)
    col = s3d.at(s3d.chamfer(s3d.box("lectern_column", 180, 180, 900), 14), z=160)
    parts.extend([s3d.material(base1, *WOOD_MAT), s3d.material(base2, *TRIM_MAT), s3d.material(col, *WOOD_MAT)])
    # Angled reading desk with book-stop lip
    desk = s3d.at(s3d.chamfer(s3d.box("reading_desk", 720, 580, 46), 8), z=1060, rx=-22)
    lip = s3d.at(s3d.box("book_stop_lip", 680, 34, 48), y=-260, z=990, rx=-22)
    parts.extend([s3d.material(desk, *WOOD_MAT), s3d.material(lip, *TRIM_MAT)])
    # Open spellbook resting on reading desk
    cover = s3d.at(s3d.box("book_cover", 440, 310, 22), z=1096, rx=-22)
    page_l = s3d.at(s3d.box("book_page_l", 196, 286, 26), x=-104, z=1112, rx=-22, ry=6)
    page_r = s3d.at(s3d.box("book_page_r", 196, 286, 26), x=104, z=1112, rx=-22, ry=-6)
    parts.extend([s3d.material(cover, *TRIM_MAT), s3d.material(page_l, *PAGE_MAT), s3d.material(page_r, *PAGE_MAT)])
    sigil = s3d.at(s3d.box("lectern_front_sigil", 110, 20, 160), y=-96, z=610)
    parts.append(s3d.material(sigil, *GLOW_MAT))
    return s3d.assembly("lectern_oak_eagle", *parts)
