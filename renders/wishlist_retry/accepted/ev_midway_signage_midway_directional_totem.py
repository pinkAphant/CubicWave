"""Stylized low-poly midway directional totem with 6 staggered arrow boards."""
import sand3d as s3d

PINE = ("pine", "#B8884E")
CONCRETE = ("concrete", "#888A88")
GOLD = ("painted_metal", "#E8B820")
RED = ("painted_metal", "#C8342A")
TEAL = ("painted_metal", "#2A8C82")

WIDTH = 780
DEPTH = 780
HEIGHT = 2650


def build():
    parts = []
    with s3d.facets(12):
        # Turned pine signpost in concrete planter drum seated at z=0
        planter = s3d.at(
            s3d.material(s3d.cylinder("concrete_planter_drum", 780, 420), *CONCRETE),
            z=0,
        )
        post = s3d.at(
            s3d.material(s3d.cylinder("turned_pine_signpost", 140, 2230), *PINE),
            z=420,
        )
        finial = s3d.at(
            s3d.material(s3d.sphere("gold_pineapple_finial", 180), *GOLD),
            z=2470,
        )
        parts.extend([planter, post, finial])

    # 6 staggered painted_metal arrow boards
    arrow_profile = [
        (-260, -55),
        (120, -55),
        (120, -110),
        (260, 0),
        (120, 110),
        (120, 55),
        (-260, 55),
    ]
    board_mats = [GOLD, RED, TEAL, GOLD, RED, TEAL]
    for i, mat in enumerate(board_mats):
        bz = 680 + i * 280
        bx = -120 if i % 2 == 0 else 120
        board = s3d.at(
            s3d.material(s3d.extrude(f"directional_arrow_{i + 1}", s3d.poly(arrow_profile), 36), *mat),
            x=bx,
            y=-70,
            z=bz,
            rx=90,
        )
        parts.append(board)

    return s3d.assembly("ev_midway_signage_midway_directional_totem", *parts)
