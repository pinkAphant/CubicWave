"""Blow-molded high-visibility orange plastic water-filled roadwork Jersey barrier at z=0 (1800x560x820mm), smashable dynamic prop (PIECE_META dynamic_root=True, dynamic mass 35 kg).

Chamfered Jersey silhouette with interlocking vertical end-lug knuckle joints, recessed
side stiffening ribs, white reflective stripe band, and a black rubber top fill cap.
Materials: plastic, glossy_plastic, rubber.
"""
import sand3d as s3d

W, D, H = 1800, 560, 820
BODY_L = 1710
BODY_H = 810
ORANGE = ("plastic", "#e8641e")
WHITE = ("glossy_plastic", "#f2f2ee")
RUBBER = ("rubber", "#26262a")

PIECE_META = {
    "dynamic_root": True,
    "root_node": "plastic_barrier_body",
    "mass_kg": {"plastic_barrier_body": 35.0},
    "root_extras": {"propRole": "barrier_jersey_plastic_water", "contactDots": []},
}

# Chamfered plastic Jersey section as (u, v) = (-z, y); ry=90 -> (w, v, -u).
SECTION = [
    (0, -280), (0, 280), (-20, 280), (-75, 260), (-330, 100),
    (-BODY_H, 75), (-BODY_H, -75), (-330, -100), (-75, -260), (-20, -280),
]


def build():
    body = s3d.at(s3d.extrude("plastic_barrier_body", s3d.poly(SECTION), BODY_L), ry=90, x=-BODY_L / 2)

    # Recessed side stiffening ribs cut into the near-vertical upper walls.
    for k in range(4):
        xp = -600 + k * 400
        for sy in (-1, 1):
            body = s3d.cut(body, s3d.at(
                s3d.box(f"rib_recess_{k}_{'n' if sy < 0 else 'p'}", 60, 24, 200),
                x=xp, y=sy * 80, z=595))
    body = s3d.material(body, *ORANGE)

    # Interlocking vertical end-lug knuckles on both ends.
    with s3d.facets(10):
        knuckles = [
            s3d.at(s3d.cylinder(f"end_knuckle_{tag}", 90, 560), x=sx * (BODY_L / 2), z=120)
            for tag, sx in (("l", -1), ("r", 1))
        ]
    for kn in knuckles:
        s3d.material(kn, *ORANGE)

    # White reflective stripe band, proud of the near-vertical upper walls.
    bands = []
    for tag, sy in (("n", -1), ("p", 1)):
        band = s3d.at(s3d.box(f"reflective_band_{tag}", 1500, 14, 110), y=sy * 88, z=480)
        bands.append(s3d.material(band, *WHITE))

    # Black rubber fill cap on the crown.
    with s3d.facets(10):
        cap = s3d.at(s3d.cylinder("fill_cap", 120, 10), x=0, z=810)
    cap = s3d.material(cap, *RUBBER)

    return s3d.assembly("barrier_jersey_plastic_water", body, *knuckles, *bands, cap)
