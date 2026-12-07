"""Low horizontal 3-tier open pine bookcase 1100x340x1080 mm."""
import sand3d as s3d

PINE = ("pine", "#C59B65")


def build():
    parts = []
    plinth = s3d.material(s3d.box("plinth_base", 1100, 340, 60), *PINE)
    plinth = s3d.at(plinth, z=0)
    plinth = s3d.chamfer(plinth, 12)
    parts.append(plinth)
    for i, lx in enumerate((-538, 538)):
        side = s3d.material(s3d.box("side_panel_%d" % i, 24, 340, 996), *PINE)
        side = s3d.at(side, x=lx, z=60)
        parts.append(side)
    back = s3d.material(s3d.box("back_panel", 1044, 20, 996), *PINE)
    back = s3d.at(back, y=150, z=60)
    parts.append(back)
    # Shelf slabs (tops at 84, 413, 742) between the sides, backs flush on the panel
    for i, zb in enumerate((64, 393, 722)):
        sh = s3d.material(s3d.box("shelf_%d" % i, 1052, 300, 20), *PINE)
        sh = s3d.at(sh, z=zb)
        parts.append(sh)
    top = s3d.material(s3d.box("top_slab", 1100, 340, 24), *PINE)
    top = s3d.at(top, z=1056)
    top = s3d.chamfer(top, 12)
    parts.append(top)
    return s3d.assembly("bookshelf_low_3tier_pine", *parts)
