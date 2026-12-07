"""wall_barn_board_red — ranch-red board-and-batten timber wall (3000 x 220 x 3000).

190 mm ranch-red sheathing flush at interior Y = +100 mm; white corner battens
and top/bottom trim rails occupying Y in [-120, -90]; 7 vertical red wood board
battens across X = -1050..+1050 recessed 4 mm inside trim ('battens_v', no_collider).
"""
import sand3d as s3d

W, D, H = 3000, 220, 3000
CORE_T = 190
TRIM_W, RAIL_H = 140, 140

WALL_MAT = ("painted_metal", "#b3362e")
TRIM_MAT = ("pine", "#f5f2ea")
BATTEN_MAT = ("pine", "#992922")

PIECE_META = {"no_collider": ["battens_v"]}


def build():
    board_wall = s3d.material(
        s3d.at(s3d.box("board_wall", W, CORE_T, H), y=100 - CORE_T / 2),
        *WALL_MAT,
    )
    rel_t = D - CORE_T
    rel_y = -120 + rel_t / 2
    batten_l = s3d.material(
        s3d.at(s3d.box("batten_l", TRIM_W, rel_t, H),
               x=-(W / 2 - TRIM_W / 2), y=rel_y, z=0),
        *TRIM_MAT,
    )
    batten_r = s3d.material(
        s3d.at(s3d.box("batten_r", TRIM_W, rel_t, H),
               x=+(W / 2 - TRIM_W / 2), y=rel_y, z=0),
        *TRIM_MAT,
    )
    rail_w = W - 2 * TRIM_W
    rail_bot = s3d.material(
        s3d.at(s3d.box("rail_bot", rail_w, rel_t, RAIL_H), y=rel_y, z=0),
        *TRIM_MAT,
    )
    rail_top = s3d.material(
        s3d.at(s3d.box("rail_top", rail_w, rel_t, RAIL_H),
               y=rel_y, z=H - RAIL_H),
        *TRIM_MAT,
    )

    battens_v = None
    batten_h = H - 2 * RAIL_H
    for bx in range(-1050, 1051, 350):
        rib = s3d.material(
            s3d.at(s3d.box("battens_v", 50, 26, batten_h),
                   x=bx, y=-103, z=RAIL_H),
            *BATTEN_MAT,
        )
        battens_v = rib if battens_v is None else s3d.join(battens_v, rib)

    return s3d.assembly(
        "wall_barn_board_red",
        board_wall, batten_l, batten_r, rail_bot, rail_top, battens_v,
    )


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/wall_barn_board_red_3x3.glb")
