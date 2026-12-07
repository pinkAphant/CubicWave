"""Open retro red-and-black checkers game board (380x380x48mm)."""
import sand3d as s3d

BIRCH = ("birch", "#D6B484")
CRIMSON = ("glossy_plastic", "#C4322A")
CHARCOAL = ("glossy_plastic", "#23262A")


def build():
    board_frame = s3d.at(
        s3d.material(s3d.box("birch_board_base", 380, 380, 18), *BIRCH),
        x=0,
        y=0,
        z=0,
    )
    playfield = s3d.at(
        s3d.material(s3d.box("charcoal_playfield", 324, 324, 10), *CHARCOAL),
        x=0,
        y=0,
        z=12,
    )
    parts = [board_frame, playfield]

    # 6x6 alternating crimson squares (18 tiles * 12 tris = 216 tris)
    tile_sz = 54
    for r in range(6):
        for c in range(6):
            if (r + c) % 2 == 0:
                tx = (c - 2.5) * tile_sz
                ty = (r - 2.5) * tile_sz
                tile = s3d.at(
                    s3d.material(s3d.box(f"red_tile_{r}_{c}", tile_sz - 2, tile_sz - 2, 10), *CRIMSON),
                    x=tx,
                    y=ty,
                    z=14,
                )
                parts.append(tile)

    # 12 chunky 34mm dia x 12mm thick checker discs (including 1 double-high king -> 13 discs)
    red_coords = [
        (-2.5, -2.5), (-0.5, -2.5), (1.5, -2.5),
        (-1.5, -1.5), (0.5, -1.5), (2.5, -1.5),
    ]
    black_coords = [
        (-2.5, 1.5), (-0.5, 1.5), (1.5, 1.5),
        (-1.5, 2.5), (0.5, 2.5), (2.5, 2.5),
    ]
    with s3d.facets(6):
        for i, (cx, cy) in enumerate(red_coords):
            cz = 24 if (i % 2 == 0) else 22
            disc = s3d.at(
                s3d.material(s3d.cylinder(f"checker_red_{i+1}", 34, 12), *CRIMSON),
                x=cx * tile_sz,
                y=cy * tile_sz,
                z=cz,
            )
            parts.append(disc)
        # Stacked king on first red checker
        king = s3d.at(
            s3d.material(s3d.cylinder("checker_red_king", 34, 12), *CRIMSON),
            x=red_coords[0][0] * tile_sz,
            y=red_coords[0][1] * tile_sz,
            z=36,
        )
        parts.append(king)

        for i, (cx, cy) in enumerate(black_coords):
            cz = 24 if (i % 2 == 0) else 22
            disc = s3d.at(
                s3d.material(s3d.cylinder(f"checker_black_{i+1}", 34, 12), *CHARCOAL),
                x=cx * tile_sz,
                y=cy * tile_sz,
                z=cz,
            )
            parts.append(disc)

    return s3d.assembly("game_board_checkers_open", *parts)
