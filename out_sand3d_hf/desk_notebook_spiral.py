"""Closed spiral-bound college notebook with teal covers, cream pages, and 9 wire loops."""
import sand3d as s3d

TEAL = ("plastic", "#2C7A82")
CREAM = ("plastic", "#F2ECE0")
STEEL = ("brushed_steel", "#CFD4DA")


def build():
    # Total dims: 196 x 252 x 24 mm (x=-98..+98, y=-126..+126, z=0..24)
    bottom_cover = s3d.at(s3d.material(s3d.box("teal_bottom_cover", 184, 252, 8), *TEAL), x=6, z=0)
    page_slab = s3d.at(s3d.material(s3d.box("cream_page_slab", 174, 240, 10), *CREAM), x=5, z=7)
    top_cover = s3d.at(s3d.material(s3d.box("teal_top_cover", 184, 252, 8), *TEAL), x=6, z=16)
    parts = [bottom_cover, page_slab, top_cover]

    for i in range(9):
        ly = -104 + i * 26
        parts.append(
            s3d.at(s3d.material(s3d.box(f"spiral_loop_{i}", 16, 10, 24), *STEEL), x=-90, y=ly, z=0)
        )

    return s3d.assembly("desk_notebook_spiral", *parts)
