"""Red plastic diner oval basket lined with checkered paper holding a double cheeseburger and fries."""
import sand3d as s3d

BASKET_RED = ("plastic", "#D42626")
PAPER_WHITE = ("plastic", "#F4F4F0")
BUN = ("oak", "#C68642")
PATTY = ("steel", "#5E3A20")
CHEESE = ("plastic", "#F2B705")
LETTUCE = ("leaf", "#4CA64C")
TOMATO = ("plastic", "#D42626")
FRIES = ("plastic", "#FFCA3A")

W, D, H = 240, 160, 110


def build():
    parts = []
    # Red plastic oval basket (240 x 160 x 44)
    basket_outer = s3d.at(s3d.material(s3d.box("diner_basket", W, D, 44), *BASKET_RED), z=0)
    basket_cut = s3d.at(s3d.box("basket_cavity", W - 20, D - 20, 36), z=10)
    basket = s3d.cut(basket_outer, basket_cut)
    parts.append(basket)

    # Checkered paper liner
    liner = s3d.at(s3d.material(s3d.box("checkered_liner", W - 24, D - 24, 10), *PAPER_WHITE), z=10)
    parts.append(liner)

    # Double cheeseburger on left (x=-56)
    with s3d.facets(8):
        bot_bun = s3d.at(s3d.material(s3d.cylinder("burger_bot_bun", 104, 16), *BUN), x=-56, y=-10, z=20)
        patty_1 = s3d.at(s3d.material(s3d.cylinder("burger_patty_1", 108, 14), *PATTY), x=-56, y=-10, z=36)
        cheese_1 = s3d.at(s3d.material(s3d.box("burger_cheese_1", 112, 112, 6), *CHEESE), x=-56, y=-10, z=50)
        patty_2 = s3d.at(s3d.material(s3d.cylinder("burger_patty_2", 108, 14), *PATTY), x=-56, y=-10, z=56)
        cheese_2 = s3d.at(s3d.material(s3d.box("burger_cheese_2", 112, 112, 6), *CHEESE), x=-56, y=-10, z=70)
        lettuce = s3d.at(s3d.material(s3d.cylinder("burger_lettuce", 114, 8), *LETTUCE), x=-56, y=-10, z=76)
        tomato = s3d.at(s3d.material(s3d.cylinder("burger_tomato", 96, 6), *TOMATO), x=-56, y=-10, z=84)
        top_bun = s3d.at(s3d.material(s3d.cylinder("burger_top_bun", 104, 20), *BUN), x=-56, y=-10, z=90)
        parts.extend([bot_bun, patty_1, cheese_1, patty_2, cheese_2, lettuce, tomato, top_bun])

    # French fries on right (x=+56)
    for i, (fx, fy, fh) in enumerate([
        (36, -30, 76), (56, -36, 84), (76, -26, 72),
        (42, -6, 88), (64, -4, 80), (84, -10, 74),
        (46, 18, 78), (68, 22, 86), (86, 14, 70),
    ]):
        fry = s3d.at(s3d.material(s3d.box(f"fry_{i}", 14, 14, fh), *FRIES), x=fx, y=fy, z=20)
        parts.append(fry)

    return s3d.assembly("food_burger_fries_basket_diner", *parts)
