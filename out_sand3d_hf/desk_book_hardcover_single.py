"""Clothbound hardcover book lying flat with brass spine rib bands and recessed page block."""
import sand3d as s3d

BURGUNDY = ("fabric", "#7A242D")
BRASS = ("brass", "#D8AB4E")
CREAM = ("plastic", "#F2ECE0")


def build():
    bottom_board = s3d.at(s3d.material(s3d.box("bottom_board", 160, 240, 8), *BURGUNDY), x=4, z=0)
    top_board = s3d.at(s3d.material(s3d.box("top_board", 160, 240, 8), *BURGUNDY), x=4, z=30)
    page_block = s3d.at(s3d.material(s3d.box("page_block", 148, 224, 22), *CREAM), x=4, z=8)
    spine = s3d.at(s3d.material(s3d.box("book_spine", 14, 232, 30), *BURGUNDY), x=-75, z=4)

    ribs = []
    for i, ry in enumerate((-70, 0, 70)):
        ribs.append(
            s3d.at(s3d.material(s3d.box(f"brass_spine_rib_{i}", 10, 14, 26), *BRASS), x=-79, y=ry, z=6)
        )

    return s3d.assembly("desk_book_hardcover_single", bottom_board, top_board, page_block, spine, *ribs)
