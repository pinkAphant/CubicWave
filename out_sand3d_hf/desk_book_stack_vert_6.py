"""Shelf-filling vertical standing block of 6 varied hardcover books."""
import sand3d as s3d

CREAM = ("plastic", "#F2ECE0")
BRASS = ("brass", "#D8AB4E")
SPECS = [
    ("burgundy", ("fabric", "#7A242D"), 42, 172, 256),
    ("navy", ("fabric", "#253E66"), 38, 164, 240),
    ("mustard", ("fabric", "#E0AC3B"), 34, 160, 228),
    ("sage", ("fabric", "#6A8D73"), 44, 170, 260),
    ("charcoal", ("fabric", "#363A40"), 40, 166, 246),
    ("cream", ("fabric", "#DDD6C5"), 42, 168, 234),
]


def build():
    parts = []
    cx = -120
    for name, mat, w, d, h in SPECS:
        x = cx + w // 2
        cover = s3d.at(s3d.material(s3d.box(f"{name}_cover", w, d, h), *mat), x=x, y=-2, z=0)
        pages = s3d.at(
            s3d.material(s3d.box(f"{name}_pages", w - 12, d - 12, h - 14), *CREAM),
            x=x, y=8, z=7,
        )
        stripe = s3d.at(
            s3d.material(s3d.box(f"{name}_brass_stripe", w - 10, 8, 14), *BRASS),
            x=x, y=-(d // 2) - 2, z=h - 48,
        )
        parts.extend([cover, pages, stripe])
        cx += w

    return s3d.assembly("desk_book_stack_vert_6", *parts)
