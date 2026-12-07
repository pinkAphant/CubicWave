"""Varrock Palace archive lectern with lower tome cubby (820x640x1320mm)."""
import sand3d as s3d

WOOD_MAT = ('walnut', '#5C3A23')
TRIM_MAT = ('brass', '#C89F42')
PAGE_MAT = ('fabric', '#EFE4CC')
GLOW_MAT = ('light', '#FFD666')


def build():
    parts = []
    cab_raw = s3d.chamfer(s3d.box("lectern_cab_raw", 700, 540, 1100), 12)
    cubby = s3d.at(s3d.box("tome_cubby", 600, 500, 360), y=-80, z=220)
    parts.append(s3d.material(s3d.cut(cab_raw, cubby), *WOOD_MAT))
    tome = s3d.at(s3d.box("stored_tome", 240, 180, 64), x=-80, y=-40, z=225)
    parts.append(s3d.material(tome, *TRIM_MAT))
    # Angled reading desk with book-stop lip
    desk = s3d.at(s3d.chamfer(s3d.box("reading_desk", 820, 640, 46), 8), z=1100, rx=-22)
    lip = s3d.at(s3d.box("book_stop_lip", 780, 34, 48), y=-290, z=1030, rx=-22)
    parts.extend([s3d.material(desk, *WOOD_MAT), s3d.material(lip, *TRIM_MAT)])
    # Open spellbook resting on reading desk
    cover = s3d.at(s3d.box("book_cover", 440, 310, 22), z=1136, rx=-22)
    page_l = s3d.at(s3d.box("book_page_l", 196, 286, 26), x=-104, z=1152, rx=-22, ry=6)
    page_r = s3d.at(s3d.box("book_page_r", 196, 286, 26), x=104, z=1152, rx=-22, ry=-6)
    parts.extend([s3d.material(cover, *TRIM_MAT), s3d.material(page_l, *PAGE_MAT), s3d.material(page_r, *PAGE_MAT)])
    sigil = s3d.at(s3d.box("lectern_front_sigil", 110, 20, 160), y=-96, z=630)
    parts.append(s3d.material(sigil, *GLOW_MAT))
    return s3d.assembly("lectern_library_archive", *parts)
