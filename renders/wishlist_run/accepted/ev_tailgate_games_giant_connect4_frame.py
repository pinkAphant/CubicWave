"""Freestanding 7x6 giant Connect Four game frame with 16 jumbo discs."""
import sand3d as s3d

OAK = ("oak", "#8A5E36")
RED = ("plastic", "#D83228")
YELLOW = ("plastic", "#E8B820")

FRAME_W = 1220
FRAME_H = 1180
FRAME_D = 460
SIDE_W = 120
BOT_H = 120
TOP_H = 120
PLAY_W = FRAME_W - 2 * SIDE_W  # 980
PLAY_H = FRAME_H - BOT_H - TOP_H  # 940


def build():
    parts = []
    # Oak frame: two side posts, bottom rail, top rail
    left_post = s3d.at(
        s3d.material(s3d.box("frame_left_post", SIDE_W, FRAME_D, PLAY_H), *OAK),
        x=-(FRAME_W // 2 - SIDE_W // 2),
        y=0,
        z=BOT_H,
    )
    right_post = s3d.at(
        s3d.material(s3d.box("frame_right_post", SIDE_W, FRAME_D, PLAY_H), *OAK),
        x=FRAME_W // 2 - SIDE_W // 2,
        y=0,
        z=BOT_H,
    )
    bot_rail = s3d.at(
        s3d.material(s3d.box("frame_bottom_rail", PLAY_W, FRAME_D, BOT_H), *OAK),
        x=0,
        y=0,
        z=0,
    )
    top_rail = s3d.at(
        s3d.material(s3d.box("frame_top_rail", PLAY_W, FRAME_D, TOP_H), *OAK),
        x=0,
        y=0,
        z=FRAME_H - TOP_H,
    )
    parts.extend([left_post, right_post, bot_rail, top_rail])

    # 16 jumbo faceted game discs (8 red, 8 yellow) seated in 4 columns
    with s3d.facets(12):
        for col in range(4):
            cx = -330 + col * 220
            for row in range(4):
                cz = 180 + row * 220
                mat = RED if (col + row) % 2 == 0 else YELLOW
                disc = s3d.at(
                    s3d.material(s3d.cylinder(f"disc_c{col}_r{row}", 180, 120), *mat),
                    x=cx,
                    y=0,
                    z=cz,
                    rx=90,
                )
                parts.append(disc)

    return s3d.assembly("ev_tailgate_games_giant_connect4_frame", *parts)
