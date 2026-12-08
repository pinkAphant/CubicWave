"""Open corrugated pizza box with hinged lid and sliced pepperoni pizza."""
import sand3d as s3d

OAK = ("oak", "#D9C4A0")
CRUST = ("birch", "#E0B878")
SAUCE = ("ceramic", "#D42626")
CHEESE = ("plastic", "#FFE070")
PEPPERONI = ("plastic", "#A82824")

BOX_W = 360
BOX_D = 360
BOX_H = 36


def build():
    parts = []
    # Box bottom + 4 walls (360 x 360 x 36)
    box_bot = s3d.at(s3d.material(s3d.box("pizza_box_bottom", BOX_W, BOX_D, 10), *OAK), z=0)
    box_wall_f = s3d.at(s3d.material(s3d.box("pizza_box_wall_f", BOX_W, 10, 26), *OAK), y=-BOX_D // 2 + 5, z=10)
    box_wall_b = s3d.at(s3d.material(s3d.box("pizza_box_wall_b", BOX_W, 10, 26), *OAK), y=BOX_D // 2 - 5, z=10)
    box_wall_l = s3d.at(s3d.material(s3d.box("pizza_box_wall_l", 10, BOX_D - 20, 26), *OAK), x=-BOX_W // 2 + 5, z=10)
    box_wall_r = s3d.at(s3d.material(s3d.box("pizza_box_wall_r", 10, BOX_D - 20, 26), *OAK), x=BOX_W // 2 - 5, z=10)
    parts.extend([box_bot, box_wall_f, box_wall_b, box_wall_l, box_wall_r])

    # Hinged lid propped open at back (z up to ~125 mm)
    lid = s3d.at(
        s3d.material(s3d.box("pizza_box_lid", BOX_W, BOX_D, 10), *OAK),
        y=BOX_D // 2 - 10,
        z=BOX_H - 4,
        rx=-42,
    )
    parts.append(lid)

    # Pizza base, sauce, cheese, crust rim, and pepperoni slices
    with s3d.facets(12):
        pizza_base = s3d.at(s3d.material(s3d.cylinder("pizza_crust_base", 320, 14), *CRUST), z=10)
        pizza_sauce = s3d.at(s3d.material(s3d.cylinder("pizza_tomato_sauce", 296, 8), *SAUCE), z=24)
        pizza_cheese = s3d.at(s3d.material(s3d.cylinder("pizza_cheese_layer", 284, 6), *CHEESE), z=32)
        parts.extend([pizza_base, pizza_sauce, pizza_cheese])

        for i in range(8):
            import math
            ang = i * (2 * math.pi / 8)
            px = int(round(105 * math.cos(ang)))
            py = int(round(105 * math.sin(ang)))
            pep = s3d.at(s3d.material(s3d.cylinder(f"pepperoni_{i}", 44, 6), *PEPPERONI), x=px, y=py, z=38)
            parts.append(pep)

    return s3d.assembly("food_pizza_box_open_slices", *parts)
