"""Open lay-flat hardcover journal with twin page blocks and black-and-brass fountain pen."""
import sand3d as s3d

BURGUNDY = ("leather", "#6E262E")
CREAM = ("plastic", "#F4F0E5")
BLACK = ("plastic", "#23262A")
BRASS = ("brass", "#D8AB4E")


def build():
    cover_base = s3d.at(s3d.material(s3d.box("burgundy_cover_base", 360, 240, 10), *BURGUNDY), z=0)
    pages_l = s3d.at(s3d.material(s3d.box("left_page_block", 168, 224, 18), *CREAM), x=-86, z=10)
    pages_r = s3d.at(s3d.material(s3d.box("right_page_block", 168, 224, 18), *CREAM), x=86, z=10)
    gutter = s3d.at(s3d.material(s3d.box("center_gutter_crease", 12, 224, 14), *CREAM), x=0, z=10)

    pen_body = s3d.at(s3d.material(s3d.box("fountain_pen_barrel", 12, 132, 10), *BLACK), x=88, y=-6, z=25, rz=24)
    pen_band = s3d.at(s3d.material(s3d.box("fountain_pen_brass_band", 14, 18, 12), *BRASS), x=82, y=8, z=24, rz=24)
    pen_nib = s3d.at(s3d.material(s3d.box("fountain_pen_nib", 8, 22, 8), *BRASS), x=116, y=-68, z=26, rz=24)

    return s3d.assembly(
        "desk_notebook_open_pen",
        cover_base, pages_l, pages_r, gutter,
        pen_body, pen_band, pen_nib,
    )
