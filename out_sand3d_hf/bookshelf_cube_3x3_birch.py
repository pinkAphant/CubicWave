"""Modular 3x3 open cube organizer bookshelf 1140x380x1140 mm."""
import sand3d as s3d

BIRCH = ("birch", "#D4B485")


def build():
    parts = []
    # Outer sides full height, between the full-width bottom and top decks
    for i, lx in enumerate((-552, 552)):
        side = s3d.material(s3d.box("outer_side_%d" % i, 36, 380, 1068), *BIRCH)
        side = s3d.at(side, x=lx, z=36)
        parts.append(side)
    # Shelf slabs between the sides (tops at 36, 398, 760) + full-width top deck
    for i, zb in enumerate((0, 362, 724, 1104)):
        w = 1140 if i in (0, 3) else 1068
        slab = s3d.material(s3d.box("shelf_slab_%d" % i, w, 380, 36), *BIRCH)
        slab = s3d.at(slab, z=zb)
        parts.append(slab)
    # Two vertical grid dividers
    for i, lx in enumerate((-182, 182)):
        div = s3d.material(s3d.box("divider_v_%d" % i, 20, 340, 1068), *BIRCH)
        div = s3d.at(div, x=lx, z=36)
        parts.append(div)
    # Backer board nested between the sides and shelves
    backer = s3d.material(s3d.box("backer_board", 1068, 14, 1068), *BIRCH)
    backer = s3d.at(backer, y=169, z=36)
    parts.append(backer)
    return s3d.assembly("bookshelf_cube_3x3_birch", *parts)
