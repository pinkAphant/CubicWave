import sand3d as s3d

WIDTH, DEPTH, HEIGHT = 320, 240, 85
BOOK_W, BOOK_D, COVER_H, PAGE_H = 320, 240, 10, 18
HOLDER_D, HOLDER_H = 54, 38


def build():
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box("linen_book_cover", BOOK_W, BOOK_D, COVER_H), "velvet", "#faf7f2"), x=0, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("lined_left_pages", 112, 170, PAGE_H), "fabric", "#f5f2eb"), x=-94, z=10))
    parts.append(s3d.at(s3d.material(s3d.box("lined_right_pages", 112, 170, PAGE_H), "fabric", "#f5f2eb"), x=24, z=10))
    parts.append(s3d.at(s3d.material(s3d.box("gold_book_spine", 12, BOOK_D, PAGE_H), "brass", "#d4a843"), x=-35, z=10))
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("weighted_pen_holder", HOLDER_D, HOLDER_H), "brass", "#d4a843"), x=125, y=30, z=10))
        parts.append(s3d.at(s3d.material(s3d.cylinder("quill_stem", 10, 70), "brass", "#d4a843"), x=125, y=30, z=15))
        parts.append(s3d.at(s3d.material(s3d.cone("gold_feather_quill", 28, 55, d2=10), "brass", "#d4a843"), x=125, y=30, z=30, ry=-18))
    return s3d.assembly("party_guestbook_pen_stand", *parts)
