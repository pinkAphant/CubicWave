"""Lived-in bookcase shelf-filler book row: 6 upright books + 2 diagonally leaning volumes."""
import sand3d as s3d

SPINES = (
    ("fabric", "#8B2635"),
    ("fabric", "#224870"),
    ("fabric", "#2B5B3F"),
    ("fabric", "#B8862D"),
    ("fabric", "#523266"),
    ("fabric", "#A0462C"),
    ("fabric", "#1F5E66"),
    ("fabric", "#6B4226"),
)
PAGES = ("ceramic", "#F3EEDB")

W, D, H = 380, 180, 264


def build():
    parts = []
    books_spec = [
        (-176, 28, 174, 248),
        (-146, 34, 168, 232),
        (-114, 32, 180, 264),
        (-84, 30, 164, 224),
        (-54, 32, 176, 252),
        (-22, 34, 178, 240),
    ]
    for idx, (bx, bw, bd, bh) in enumerate(books_spec):
        spine = s3d.at(s3d.material(s3d.box(f"upright_book_cover_{idx+1}", bw, bd - 4, bh), *SPINES[idx]), x=bx, y=2, z=0)
        pages = s3d.at(s3d.material(s3d.box(f"upright_book_pages_{idx+1}", bw - 8, bd - 12, bh - 12), *PAGES), x=bx, y=-6, z=6)
        parts.extend([spine, pages])

    # 2 chunky hardcover volumes leaning diagonally against rightmost upright book (-5)
    lean_1 = s3d.at(s3d.material(s3d.box("leaning_book_1_cover", 28, 172, 240), *SPINES[6]), x=76, y=0, z=6, ry=-22)
    lean_1_pg = s3d.at(s3d.material(s3d.box("leaning_book_1_pages", 20, 160, 224), *PAGES), x=76, y=-4, z=14, ry=-22)
    lean_2 = s3d.at(s3d.material(s3d.box("leaning_book_2_cover", 28, 164, 250), *SPINES[7]), x=179, y=0, z=9, ry=-40)
    lean_2_pg = s3d.at(s3d.material(s3d.box("leaning_book_2_pages", 20, 152, 226), *PAGES), x=179, y=-4, z=17, ry=-40)
    parts.extend([lean_1, lean_1_pg, lean_2, lean_2_pg])

    return s3d.assembly("desk_book_row_angled_shelf", *parts)
