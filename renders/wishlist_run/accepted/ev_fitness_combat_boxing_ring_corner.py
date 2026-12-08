"""Stylized low-poly fitness combat boxing ring corner seated at z=0 (2400x2400x2150 mm)."""
import sand3d as s3d

STEEL = ("steel", "#383E45")
CANVAS = ("fabric", "#244888")
RED = ("plastic", "#D83228")
WHITE = ("plastic", "#F2F2EE")
BLUE = ("plastic", "#2458B8")


def build():
    parts = []
    # Elevated corner deck (2400 x 2400 x 420)
    deck = s3d.at(s3d.material(s3d.box("ring_corner_deck", 2400, 2400, 420), *STEEL), z=0)
    mat = s3d.at(s3d.material(s3d.box("canvas_mat", 2320, 2320, 40), *CANVAS), z=420)
    parts.extend([deck, mat])

    # Corner turnbuckle post + padded cap (z=460..2150)
    with s3d.facets(12):
        post = s3d.at(s3d.material(s3d.cylinder("turnbuckle_post", 110, 1690), *STEEL), x=-1120, y=-1120, z=460)
        pad = s3d.at(s3d.material(s3d.cylinder("turnbuckle_pad", 160, 220), *RED), x=-1120, y=-1120, z=1930)
        parts.extend([post, pad])

    # Ring ropes along -Y and -X edges (z=680..1680)
    for rz in (680, 1180, 1680):
        r_y = s3d.at(s3d.material(s3d.box(f"rope_y_{rz}", 2240, 36, 36), *(RED if rz == 1180 else WHITE)), x=0, y=-1120, z=rz)
        r_x = s3d.at(s3d.material(s3d.box(f"rope_x_{rz}", 36, 2240, 36), *(BLUE if rz == 1180 else WHITE)), x=-1120, y=0, z=rz)
        parts.extend([r_y, r_x])

    return s3d.assembly("ev_fitness_combat_boxing_ring_corner", *parts)
