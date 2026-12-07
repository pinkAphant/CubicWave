"""Arceuus dark-stone necromancy lectern with violet soul lantern (780x620x1340mm)."""
import sand3d as s3d

WOOD_MAT = ('rock', '#383445')
TRIM_MAT = ('steel', '#4C475E')
PAGE_MAT = ('fabric', '#D4CBE0')
GLOW_MAT = ('light', '#A64DFF')


def build():
    parts = []
    base1 = s3d.chamfer(s3d.box("lectern_base_1", 608, 508, 90), 12)
    base2 = s3d.at(s3d.chamfer(s3d.box("lectern_base_2", 436, 372, 70), 10), z=90)
    col = s3d.at(s3d.chamfer(s3d.box("lectern_column", 180, 180, 960), 14), z=160)
    parts.extend([s3d.material(base1, *WOOD_MAT), s3d.material(base2, *TRIM_MAT), s3d.material(col, *WOOD_MAT)])
    # Angled reading desk with book-stop lip
    desk = s3d.at(s3d.chamfer(s3d.box("reading_desk", 780, 620, 46), 8), z=1120, rx=-22)
    lip = s3d.at(s3d.box("book_stop_lip", 740, 34, 48), y=-280, z=1050, rx=-22)
    parts.extend([s3d.material(desk, *WOOD_MAT), s3d.material(lip, *TRIM_MAT)])
    # Open spellbook resting on reading desk
    cover = s3d.at(s3d.box("book_cover", 440, 310, 22), z=1156, rx=-22)
    page_l = s3d.at(s3d.box("book_page_l", 196, 286, 26), x=-104, z=1172, rx=-22, ry=6)
    page_r = s3d.at(s3d.box("book_page_r", 196, 286, 26), x=104, z=1172, rx=-22, ry=-6)
    parts.extend([s3d.material(cover, *TRIM_MAT), s3d.material(page_l, *PAGE_MAT), s3d.material(page_r, *PAGE_MAT)])
    with s3d.facets(12):
        for i, sx in enumerate((-1, 1)):
            holder = s3d.at(s3d.cylinder("candle_holder_%d" % i, 64, 24), x=sx * 320, y=180, z=1210)
            wax = s3d.at(s3d.cylinder("candle_wax_%d" % i, 34, 140), x=sx * 320, y=180, z=1234)
            fl = s3d.at(s3d.cone("candle_flame_%d" % i, 24, 48, 0), x=sx * 320, y=180, z=1374)
            parts.extend([s3d.material(holder, *TRIM_MAT), s3d.material(wax, *PAGE_MAT), s3d.material(fl, *GLOW_MAT)])
    return s3d.assembly("lectern_arceuus_dark", *parts)
