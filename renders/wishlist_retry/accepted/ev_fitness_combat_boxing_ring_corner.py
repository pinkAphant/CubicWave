"""Stylized low-poly fitness combat boxing ring corner seated at z=0."""
import sand3d as s3d

STEEL = ("steel", "#383E45")
CANVAS = ("fabric", "#244888")
RED = ("plastic", "#D83228")
WHITE = ("plastic", "#F2F2EE")
BLUE = ("plastic", "#2458A8")
LEATHER = ("leather", "#B82424")


def build():
    parts = []
    # Elevated steel corner deck (2400 x 2400 x 320 at z=0)
    deck = s3d.at(s3d.material(s3d.box("ring_corner_deck", 2400, 2400, 320), *STEEL), z=0)
    canvas = s3d.at(s3d.material(s3d.box("canvas_mat", 2320, 2320, 40), *CANVAS), z=320)
    parts.extend([deck, canvas])

    # 4 corner turnbuckle posts (3 at -X, -Y corners + 1 at +X,-Y)
    with s3d.facets(8):
        for idx, (px, py) in enumerate([(-1120, -1120), (1120, -1120), (-1120, 1120), (1120, 1120)]):
            post = s3d.at(s3d.material(s3d.cylinder(f"post_{idx}_shaft", 96, 1830), *STEEL), x=px, y=py, z=360)
            pad = s3d.at(s3d.material(s3d.cylinder(f"post_{idx}_pad", 140, 320), *RED), x=px, y=py, z=1420)
            cap = s3d.at(s3d.material(s3d.cylinder(f"post_{idx}_cap", 110, 40), *WHITE), x=px, y=py, z=2110)
            parts.extend([post, pad, cap])

        # Ring ropes along -Y and -X edges (z=680, 1080, 1480)
        for r_idx, rz in enumerate([680, 1080, 1480]):
            rope_mat = RED if r_idx == 1 else (WHITE if r_idx == 0 else BLUE)
            rope_y = s3d.at(s3d.material(s3d.cylinder(f"rope_y_{r_idx}", 44, 2240), *rope_mat), x=-1120, y=-1120, z=rz, ry=90)
            rope_x = s3d.at(s3d.material(s3d.cylinder(f"rope_x_{r_idx}", 44, 2240), *rope_mat), x=-1120, y=-1120, z=rz, rx=-90)
            parts.extend([rope_y, rope_x])

    return s3d.assembly("ev_fitness_combat_boxing_ring_corner", *parts)
