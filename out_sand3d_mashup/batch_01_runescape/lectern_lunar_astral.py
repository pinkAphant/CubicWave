"""Lunar Astral silver-birch lectern with floating moon crystal (740x580x1380mm)."""
import sand3d as s3d

WOOD_MAT = ('birch', '#C7B89E')
TRIM_MAT = ('brushed_steel', '#9AA9BD')
PAGE_MAT = ('fabric', '#E3EDF5')
GLOW_MAT = ('light', '#7CE6FF')


def build():
    parts = []
    base1 = s3d.chamfer(s3d.box("lectern_base_1", 577, 475, 90), 12)
    base2 = s3d.at(s3d.chamfer(s3d.box("lectern_base_2", 414, 348, 70), 10), z=90)
    col = s3d.at(s3d.chamfer(s3d.box("lectern_column", 180, 180, 1000), 14), z=160)
    parts.extend([s3d.material(base1, *WOOD_MAT), s3d.material(base2, *TRIM_MAT), s3d.material(col, *WOOD_MAT)])
    # Angled reading desk with book-stop lip
    desk = s3d.at(s3d.chamfer(s3d.box("reading_desk", 740, 580, 46), 8), z=1160, rx=-22)
    lip = s3d.at(s3d.box("book_stop_lip", 700, 34, 48), y=-260, z=1090, rx=-22)
    parts.extend([s3d.material(desk, *WOOD_MAT), s3d.material(lip, *TRIM_MAT)])
    # Open spellbook resting on reading desk
    cover = s3d.at(s3d.box("book_cover", 440, 310, 22), z=1196, rx=-22)
    page_l = s3d.at(s3d.box("book_page_l", 196, 286, 26), x=-104, z=1212, rx=-22, ry=6)
    page_r = s3d.at(s3d.box("book_page_r", 196, 286, 26), x=104, z=1212, rx=-22, ry=-6)
    parts.extend([s3d.material(cover, *TRIM_MAT), s3d.material(page_l, *PAGE_MAT), s3d.material(page_r, *PAGE_MAT)])
    with s3d.facets(14):
        ring = s3d.at(s3d.torus("arcane_ring", 260, 18), y=200, z=1340, rx=90)
        gem = s3d.at(s3d.cone("arcane_gem", 68, 120, 0), y=200, z=1300)
        parts.extend([s3d.material(ring, *TRIM_MAT), s3d.material(gem, *GLOW_MAT)])
    return s3d.assembly("lectern_lunar_astral", *parts)
