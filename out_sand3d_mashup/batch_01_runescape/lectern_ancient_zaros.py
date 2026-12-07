"""Ancient Zarosian obsidian lectern with recessed scroll shelf (760x600x1300mm)."""
import sand3d as s3d

WOOD_MAT = ('rock', '#2D2A33')
TRIM_MAT = ('brass', '#C9A144')
PAGE_MAT = ('velvet', '#5E235C')
GLOW_MAT = ('light', '#C864FF')


def build():
    parts = []
    cab_raw = s3d.chamfer(s3d.box("lectern_cab_raw", 640, 500, 1080), 12)
    cubby = s3d.at(s3d.box("tome_cubby", 540, 460, 360), y=-80, z=220)
    parts.append(s3d.material(s3d.cut(cab_raw, cubby), *WOOD_MAT))
    tome = s3d.at(s3d.box("stored_tome", 240, 180, 64), x=-80, y=-40, z=225)
    parts.append(s3d.material(tome, *TRIM_MAT))
    # Angled reading desk with book-stop lip
    desk = s3d.at(s3d.chamfer(s3d.box("reading_desk", 760, 600, 46), 8), z=1080, rx=-22)
    lip = s3d.at(s3d.box("book_stop_lip", 720, 34, 48), y=-270, z=1010, rx=-22)
    parts.extend([s3d.material(desk, *WOOD_MAT), s3d.material(lip, *TRIM_MAT)])
    # Open spellbook resting on reading desk
    cover = s3d.at(s3d.box("book_cover", 440, 310, 22), z=1116, rx=-22)
    page_l = s3d.at(s3d.box("book_page_l", 196, 286, 26), x=-104, z=1132, rx=-22, ry=6)
    page_r = s3d.at(s3d.box("book_page_r", 196, 286, 26), x=104, z=1132, rx=-22, ry=-6)
    parts.extend([s3d.material(cover, *TRIM_MAT), s3d.material(page_l, *PAGE_MAT), s3d.material(page_r, *PAGE_MAT)])
    sigil = s3d.at(s3d.box("lectern_front_sigil", 110, 20, 160), y=-96, z=620)
    parts.append(s3d.material(sigil, *GLOW_MAT))
    return s3d.assembly("lectern_ancient_zaros", *parts)
