"""Modular 2x2 open cube organizer bookshelf 780x380x780 mm."""
import sand3d as s3d

BIRCH = ("birch", "#D4B485")


def build():
    parts = []
    # Outer sides between the top and bottom decks
    for i, lx in enumerate((-372, 372)):
        side = s3d.material(s3d.box("outer_side_%d" % i, 36, 380, 708), *BIRCH)
        side = s3d.at(side, x=lx, z=36)
        parts.append(side)
    # Full-width top and bottom decks
    for i, zb in enumerate((0, 744)):
        slab = s3d.material(s3d.box("outer_slab_%d" % i, 780, 380, 36), *BIRCH)
        slab = s3d.at(slab, z=zb)
        parts.append(slab)
    # Inner cross dividers (horizontal divider kept 4 mm clear of the sides' side faces)
    mid_v = s3d.material(s3d.box("center_divider_v", 20, 380, 708), *BIRCH)
    mid_v = s3d.at(mid_v, z=36)
    mid_h = s3d.material(s3d.box("center_divider_h", 708, 360, 20), *BIRCH)
    mid_h = s3d.at(mid_h, z=390)
    parts += [mid_v, mid_h]
    return s3d.assembly("bookshelf_cube_2x2_birch", *parts)
