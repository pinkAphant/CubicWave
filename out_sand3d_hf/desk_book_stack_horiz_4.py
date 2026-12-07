"""Horizontal coffee-table stack of 4 graduated hardcover books."""
import sand3d as s3d

CREAM = ("plastic", "#F2ECE0")
BOOKS = [
    ("navy", ("fabric", "#253E66"), 250, 195, 42, -5, -6, 0, 0),
    ("ochre", ("fabric", "#C98F32"), 230, 175, 38, 4, 8, 42, 6),
    ("forest", ("fabric", "#2B5E44"), 212, 162, 36, 2, 2, 80, -5),
    ("crimson", ("fabric", "#9C2B2E"), 190, 148, 32, 0, 0, 116, 4),
]


def build():
    parts = []
    for name, mat, w, d, h, bx, by, bz, rz in BOOKS:
        bottom = s3d.at(s3d.material(s3d.box(f"{name}_bottom", w, d, 8), *mat), x=bx, y=by, z=bz, rz=rz)
        pages = s3d.at(
            s3d.material(s3d.box(f"{name}_pages", w - 12, d - 12, h - 16), *CREAM),
            x=bx, y=by, z=bz + 8, rz=rz,
        )
        top = s3d.at(s3d.material(s3d.box(f"{name}_top", w, d, 8), *mat), x=bx, y=by, z=bz + h - 8, rz=rz)
        parts.extend([bottom, pages, top])

    return s3d.assembly("desk_book_stack_horiz_4", *parts)
