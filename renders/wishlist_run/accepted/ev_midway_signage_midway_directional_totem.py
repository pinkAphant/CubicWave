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
        # Turned concrete planter drum seated at z=0
        planter = s3d.at(
            s3d.material(s3d.cylinder("planter_drum", 780, 420), *CONCRETE),
            z=0,
        )
        planter_collar = s3d.at(
            s3d.material(s3d.cylinder("planter_collar", 620, 60), *CONCRETE),
            z=420,
        )
        # Turned pine signpost
        post = s3d.at(
            s3d.material(s3d.cylinder("pine_signpost", 140, HEIGHT - 480), *PINE),
            z=480,
        )
        post_cap = s3d.at(
            s3d.material(s3d.cone("post_finial_cap", 180, 120, d2=24), *GOLD),
            z=HEIGHT - 120,
        )
        parts.extend([planter, planter_collar, post, post_cap])

    # 6 staggered painted_metal arrow boards (z = 760 .. 2260)
    board_specs = [
        (760, 0, GOLD, 1),
        (1060, 180, RED, -1),
        (1360, -180, TEAL, 1),
        (1660, 180, GOLD, -1),
        (1960, -180, RED, 1),
        (2260, 180, TEAL, -1),
    ]
    for idx, (bz, bx, mat, dir_x) in enumerate(board_specs, start=1):
        board = s3d.at(
            s3d.material(s3d.box(f"arrow_board_{idx}", 420, 36, 110), *mat),
            x=bx + dir_x * 120,
            y=0,
            z=bz,
        )
        arrow_tip = s3d.at(
            s3d.material(s3d.wedge(f"arrow_tip_{idx}", 120, 36, 110), *mat),
            x=bx + dir_x * 330,
            y=0,
            z=bz,
            rz=180 if dir_x < 0 else 0,
        )
        parts.extend([board, arrow_tip])

    return s3d.assembly("ev_midway_signage_midway_directional_totem", *parts)
