"""Trade paperback novel lying flat with teal cover, mustard band, and cream page block."""
import sand3d as s3d

TEAL = ("plastic", "#2C7B88")
MUSTARD = ("plastic", "#E5B53E")
CREAM = ("plastic", "#EFE8D8")


def build():
    # Total dims: 138 x 208 x 30 mm
    bottom_cover = s3d.at(s3d.material(s3d.box("bottom_cover", 132, 208, 8), *TEAL), x=3, z=0)
    page_block = s3d.at(s3d.material(s3d.box("page_block", 120, 194, 14), *CREAM), x=3, z=8)
    top_cover = s3d.at(s3d.material(s3d.box("top_cover", 132, 208, 8), *TEAL), x=3, z=20)
    spine = s3d.at(s3d.material(s3d.box("paperback_spine", 12, 208, 28), *TEAL), x=-63, z=0)
    mustard_band = s3d.at(s3d.material(s3d.box("mustard_cover_band", 104, 52, 8), *MUSTARD), x=6, y=36, z=22)

    return s3d.assembly(
        "desk_book_paperback_single",
        bottom_cover, page_block, top_cover, spine, mustard_band,
    )
