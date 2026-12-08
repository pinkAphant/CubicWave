"""Ornate oak A-frame tarot display easel with 9 fanned cards and velvet drawer."""
import sand3d as s3d

OAK = ("oak", "#7A502C")
VELVET = ("velvet", "#5E1628")
CARD_BACK = ("fabric", "#E8DCC0")
GOLD = ("brass", "#D4A843")

WIDTH = 900
DEPTH = 680
HEIGHT = 1750


def build():
    parts = []
    # Twin A-frame oak legs (front & back)
    for side, sx in [("left", -380), ("right", 380)]:
        front_leg = s3d.at(
            s3d.material(s3d.box(f"easel_leg_front_{side}", 56, 56, 1620), *OAK),
            x=sx,
            y=-220,
            z=0,
            rx=-10,
        )
        back_leg = s3d.at(
            s3d.material(s3d.box(f"easel_leg_back_{side}", 56, 56, 1620), *OAK),
            x=sx,
            y=220,
            z=0,
            rx=10,
        )
        parts.extend([front_leg, back_leg])

    # Central display board (900 x 48 x 1180) at z=420..1600
    board = s3d.at(
        s3d.material(s3d.box("tarot_display_board", WIDTH, 48, 1180), *OAK),
        x=0,
        y=-10,
        z=420,
    )
    parts.append(board)

    # Top ornate crest bar at z=1600..1750
    crest = s3d.at(
        s3d.material(s3d.box("easel_crest_bar", WIDTH, 64, 150), *OAK),
        x=0,
        y=-10,
        z=1600,
    )
    parts.append(crest)

    # 9 fanned tarot cards pinned across the board
    for i in range(9):
        cx = -320 + i * 80
        card = s3d.at(
            s3d.material(s3d.box(f"tarot_card_{i}", 110, 16, 220), *CARD_BACK),
            x=cx,
            y=-42,
            z=920,
            ry=(i - 4) * 4,
        )
        parts.append(card)

    # Lower velvet-lined prediction drawer (open box) at z=420..620
    drawer_floor = s3d.at(
        s3d.material(s3d.box("prediction_drawer_floor", 560, 220, 24), *OAK),
        x=0,
        y=-120,
        z=420,
    )
    drawer_l = s3d.at(
        s3d.material(s3d.box("prediction_drawer_wall_l", 24, 220, 176), *OAK),
        x=-268,
        y=-120,
        z=444,
    )
    drawer_r = s3d.at(
        s3d.material(s3d.box("prediction_drawer_wall_r", 24, 220, 176), *OAK),
        x=268,
        y=-120,
        z=444,
    )
    drawer_back = s3d.at(
        s3d.material(s3d.box("prediction_drawer_wall_back", 512, 24, 176), *OAK),
        x=0,
        y=-24,
        z=444,
    )
    velvet_liner = s3d.at(
        s3d.material(s3d.box("velvet_prediction_liner", 500, 180, 16), *VELVET),
        x=0,
        y=-120,
        z=444,
    )
    parts.extend([drawer_floor, drawer_l, drawer_r, drawer_back, velvet_liner])

    return s3d.assembly("ev_fortune_booth_tarot_display_easel", *parts)
