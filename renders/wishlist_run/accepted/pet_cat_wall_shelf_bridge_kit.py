"""Coiled rope cat wall bridge and two floating perch shelves laid out for mounting: oak steps, sisal rope slats, steel brackets."""
import sand3d as s3d

OAK = ("oak", "#B58352")
SISAL = ("fabric", "#C6935A")
STEEL = ("steel", "#23262C")


def build():
    parts = []
    # two floating oak perch shelves with steel brackets
    for i, (sx, sz) in enumerate(((-220, 0), (220, 40))):
        shelf = s3d.at(s3d.material(s3d.box("perch_shelf_%d" % i, 240, 260, 24), *OAK), x=sx, z=120 + sz)
        parts.append(shelf)
        for j, bx in enumerate((sx - 80, sx + 80)):
            parts.append(s3d.at(s3d.material(s3d.box("shelf_bracket_%d_%d" % (i, j), 16, 120, 120), *STEEL), x=bx, y=60, z=24 + sz))
    # coiled rope bridge: two oak end blocks joined by sisal rope slats
    for i, bx in enumerate((-120, 120)):
        parts.append(s3d.at(s3d.material(s3d.box("bridge_block_%d" % i, 60, 120, 60), *OAK), x=bx, y=-220, z=0))
    for i in range(6):
        parts.append(s3d.at(s3d.material(s3d.box("rope_slat_%d" % i, 180, 26, 26), *SISAL), x=-90 + i * 36, y=-220, z=17))
    return s3d.assembly("pet_cat_wall_shelf_bridge_kit", *parts)
