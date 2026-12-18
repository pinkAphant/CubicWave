"""Freestanding 7x6 giant Connect Four game frame with 16 jumbo discs."""
import sand3d as s3d

OAK = ("oak", "#8A5E36")
RED = ("plastic", "#D83228")
GOLD = ("plastic", "#E8B820")

W, D, H = 1220, 460, 1180
FRAME_H = 1080


def build():
    parts = []
    # Two chunky oak side posts seated at z=0
    for sx in (-1, 1):
        post = s3d.at(
            s3d.material(s3d.box(f"oak_side_post_{sx}", 60, 460, FRAME_H), *OAK),
            x=sx * (W // 2 - 30),
            z=0,
        )
        parts.append(post)

    # Top and bottom oak crossbeams
    for sz in (0, FRAME_H - 60):
        beam = s3d.at(
            s3d.material(s3d.box(f"oak_crossbeam_{sz}", W - 120, 40, 60), *OAK),
            x=0,
            y=0,
            z=sz,
        )
        parts.append(beam)

    # 6 horizontal oak shelf rails (z = 120, 280, 440, 600, 760, 920)
    for i in range(6):
        rail = s3d.at(
            s3d.material(s3d.box(f"oak_shelf_rail_{i}", W - 120, 32, 24), *OAK),
            x=0,
            y=0,
            z=120 + i * 160,
        )
        parts.append(rail)

    # 16 faceted jumbo game discs (8 red, 8 gold) seated on shelf rails
    with s3d.facets(12):
        for i in range(8):
            col = i % 4
            row = i // 4
            cx = -420 + col * 280
            cz = 144 + row * 160
            mat = RED if (col + row) % 2 == 0 else GOLD
            disc = s3d.at(
                s3d.material(s3d.cylinder(f"connect4_disc_{i}", 140, 48), *mat),
                x=cx,
                y=0,
                z=cz,
                rx=90,
            )
            parts.append(disc)

    return s3d.assembly("ev_tailgate_games_giant_connect4_frame", *parts)
