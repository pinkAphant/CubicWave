"""End-grain butcher block cutting board with chef knife, tomato, and sliced carrots."""
import sand3d as s3d

OAK = ("oak", "#9C6B3B")
CHROME = ("chrome", "#D8DEE6")
TOMATO = ("glossy_plastic", "#D42626")
CARROT = ("plastic", "#E87A24")


def build():
    parts = []
    # Thick oak butcher block board (420 x 280 x 36)
    board = s3d.at(s3d.material(s3d.box("butcher_block_board", 420, 280, 36), *OAK), z=0)
    parts.append(board)

    # Chef knife resting on board
    with s3d.facets(8):
        knife_blade = s3d.at(
            s3d.material(s3d.wedge("chef_knife_blade", 180, 36, 14, top=4), *CHROME),
            x=-40,
            y=-60,
            z=36,
        )
        knife_handle = s3d.at(
            s3d.material(s3d.box("chef_knife_handle", 110, 28, 22), *OAK),
            x=105,
            y=-60,
            z=36,
        )
        parts.extend([knife_blade, knife_handle])

        # Tomato + carrot coins
        tomato = s3d.at(
            s3d.material(s3d.sphere("tomato", 68), *TOMATO),
            x=110,
            y=60,
            z=36,
        )
        parts.append(tomato)
        for i in range(4):
            coin = s3d.at(
                s3d.material(s3d.cylinder(f"carrot_coin_{i}", 34, 12), *CARROT),
                x=-120 + i * 42,
                y=70,
                z=36,
            )
            parts.append(coin)

    return s3d.assembly("food_cutting_board_veggies_prep", *parts)
