"""Open parody property-trading board game 'Rent Baron' (480x480x56mm)."""
import sand3d as s3d

SAGE = ("plastic", "#C8DFC8")
ORANGE = ("plastic", "#E87A24")
BLUE = ("plastic", "#2A64B0")
GREEN = ("plastic", "#2E8B57")
RED = ("plastic", "#C9342B")
YELLOW = ("plastic", "#E8C024")
PURPLE = ("plastic", "#7A3E98")
BRASS = ("brass", "#D8A84E")
WHITE = ("plastic", "#F4F2EC")


def build():
    board = s3d.at(s3d.material(s3d.box("board_slab", 480, 480, 18), *SAGE), x=0, y=0, z=0)
    parts = [board]

    # Colorful perimeter property-block strips
    strips = [
        ("s_bot", 0, -210, 360, 44, PURPLE),
        ("s_top", 0, 210, 360, 44, RED),
        ("s_left", -210, 0, 44, 360, ORANGE),
        ("s_right", 210, 0, 44, 360, BLUE),
    ]
    for name, sx, sy, sw, sd, mat in strips:
        parts.append(s3d.at(s3d.material(s3d.box(name, sw, sd, 10), *mat), x=sx, y=sy, z=12))

    # Two angled card decks in center
    deck_1 = s3d.at(s3d.material(s3d.box("chance_card_deck", 70, 100, 18), *ORANGE), x=-70, y=40, z=18, rz=35)
    deck_2 = s3d.at(s3d.material(s3d.box("chest_card_deck", 70, 100, 18), *BLUE), x=70, y=-40, z=18, rz=35)
    parts.extend([deck_1, deck_2])

    # 6 miniature green houses + 2 red hotels along top strip
    for i in range(6):
        parts.append(s3d.at(s3d.material(s3d.box(f"house_{i+1}", 24, 20, 22), *GREEN), x=-140 + i * 38, y=185, z=18))
    for i in range(2):
        parts.append(s3d.at(s3d.material(s3d.box(f"hotel_{i+1}", 36, 24, 34), *RED), x=100 + i * 50, y=185, z=22))

    # 4 brass player tokens + twin white 18mm cube dice
    with s3d.facets(6):
        for i, (tx, ty) in enumerate([(-180, -180), (-150, -180), (180, -180), (180, 180)]):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"brass_token_{i+1}", 20, 24), *BRASS), x=tx, y=ty, z=18))

    die_1 = s3d.at(s3d.material(s3d.box("die_1", 18, 18, 22), *WHITE), x=-20, y=-90, z=16, rz=15)
    die_2 = s3d.at(s3d.material(s3d.box("die_2", 18, 18, 22), *WHITE), x=14, y=-100, z=16, rz=-20)
    parts.extend([die_1, die_2])

    return s3d.assembly("game_board_mogul_open", *parts)
