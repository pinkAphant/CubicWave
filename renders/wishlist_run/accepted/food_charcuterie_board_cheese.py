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

    # Brie wedge (40 x 110 x 40)
    brie = s3d.at(s3d.material(s3d.wedge("brie_wedge", 40, 110, 40), *BRIE), x=-130, y=10, z=24)
    parts.append(brie)

    # Cheddar blocks (2 x 44 x 36)
    for i, cx in enumerate((-40, 16)):
        ch = s3d.at(s3d.material(s3d.box(f"cheddar_block_{i}", 44, 44, 36), *CHEDDAR), x=cx, y=-40, z=24)
        parts.append(ch)

    # Grape cluster (6 spheres)
    with s3d.facets(8):
        for i, (gx, gy) in enumerate(((100, 20), (130, 20), (115, 48), (100, 76), (130, 76), (115, 104))):
            grape = s3d.at(s3d.material(s3d.sphere(f"grape_{i}", 28), *GRAPE), x=gx, y=gy, z=24)
            parts.append(grape)

    # Crackers (4 stacked slabs)
    for i in range(4):
        cr = s3d.at(s3d.material(s3d.box(f"cracker_{i}", 64, 64, 10), *CRACKER), x=-130, y=-70, z=24 + i * 10)
        parts.append(cr)

    # Cheese knife (12 x 140 x 12)
    knife = s3d.at(s3d.material(s3d.box("cheese_knife", 12, 140, 12), *STEEL), x=160, y=0, z=24)
    parts.append(knife)

    return s3d.assembly("food_charcuterie_board_cheese", *parts)
