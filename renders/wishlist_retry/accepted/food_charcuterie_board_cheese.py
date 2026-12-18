"""Live-edge walnut charcuterie board with brie wedge, cheddar blocks, grapes, and crackers."""
import sand3d as s3d

WALNUT = ("walnut", "#5A3820")
BRIE = ("ceramic", "#F4E8C8")
CHEDDAR = ("ceramic", "#E89B2E")
GRAPE = ("glossy_plastic", "#7B2CBF")
CRACKER = ("ceramic", "#D8B47A")
STEEL = ("brushed_steel", "#C8CDD4")


def build():
    parts = []
    # Live-edge walnut paddle board (420 x 260 x 24)
    board = s3d.at(s3d.material(s3d.box("walnut_board", 420, 260, 24), *WALNUT), z=0)
    parts.append(board)

    # Brie wedge (40 x 120 x 40)
    brie = s3d.at(s3d.material(s3d.box("brie_wedge", 40, 120, 40), *BRIE), x=-110, y=0, z=24)
    # 3 cheddar blocks (40 x 40 x 40)
    for i in range(3):
        ch = s3d.at(s3d.material(s3d.box(f"cheddar_block_{i}", 40, 40, 40), *CHEDDAR), x=-40, y=-60 + i * 60, z=24)
        parts.append(ch)

    # Grape cluster (6 spheres d=24)
    with s3d.facets(8):
        for i in range(6):
            gx = 40 + (i % 3) * 26
            gy = -40 + (i // 3) * 26
            gr = s3d.at(s3d.material(s3d.sphere(f"grape_{i}", 24), *GRAPE), x=gx, y=gy, z=24)
            parts.append(gr)

    # 4 crackers (60 x 40 x 10)
    for i in range(4):
        cr = s3d.at(s3d.material(s3d.box(f"cracker_{i}", 60, 40, 10), *CRACKER), x=140, y=-60 + i * 40, z=24)
        parts.append(cr)

    # Cheese knife (12 x 180 x 12)
    knife = s3d.at(s3d.material(s3d.box("cheese_knife", 12, 180, 12), *STEEL), x=180, y=0, z=24)
    parts.append(knife)

    return s3d.assembly("food_charcuterie_board_cheese", *parts)
