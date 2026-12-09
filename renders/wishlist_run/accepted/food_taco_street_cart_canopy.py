"""Wheeled stainless-steel street taco cart with striped awning."""
import sand3d as s3d

STEEL = ("steel", "#D0D6DC")
RED = ("painted_metal", "#D42626")
GREEN = ("fabric", "#24A848")
WHITE = ("fabric", "#F4F4F0")
DARK = ("rubber", "#1E2024")
CHROME = ("chrome", "#CFD6DC")

W, D, H = 1650, 820, 2150


def build():
    parts = []
    # 4 spoked wheels at z=0..320 (ry=90 centers Z at 0, so z=160 puts bottom at 0)
    with s3d.facets(10):
        for wx in (-680, 680):
            for wy in (-320, 320):
                parts.append(s3d.at(s3d.material(s3d.cylinder(f"wheel_{wx}_{wy}", 320, 56), *DARK), x=wx - 28, y=wy, z=160, ry=90))
                parts.append(s3d.at(s3d.material(s3d.cylinder(f"hub_{wx}_{wy}", 110, 68), *CHROME), x=wx - 34, y=wy, z=160, ry=90))

    # Lower chassis frame & upper stainless counter (1650 x 720 x 920 at z=280..1200)
    parts.append(s3d.at(s3d.material(s3d.box("chassis_frame", 1540, 660, 60), *STEEL), z=280))
    parts.append(s3d.at(s3d.material(s3d.box("cart_body", 1610, 680, 840), *STEEL), z=340))
    parts.append(s3d.at(s3d.material(s3d.box("front_red_panel", 1590, 24, 760), *RED), y=-346, z=380))
    parts.append(s3d.at(s3d.material(s3d.box("counter_top", W, 720, 40), *STEEL), z=1180))

    # Built-in plancha grill & 3 salsa cambros on counter
    parts.append(s3d.at(s3d.material(s3d.box("plancha_grill", 480, 420, 36), *DARK), x=-480, z=1220))
    with s3d.facets(8):
        for i, cx in enumerate((80, 240, 400)):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"cambro_{i}", 130, 110), *CHROME), x=cx, y=-120, z=1220))
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"cambro_lid_{i}", 136, 20), *CHROME), x=cx, y=-120, z=1330))

    # 4 canopy posts (z=1220..2040) + striped fabric awning (z=2040..2150)
    for px in (-740, 740):
        for py in (-300, 300):
            parts.append(s3d.at(s3d.material(s3d.box(f"post_{px}_{py}", 36, 36, 820), *CHROME), x=px, y=py, z=1220))

    parts.append(s3d.at(s3d.material(s3d.box("awning_green", W, D, 70), *GREEN), z=2040))
    parts.append(s3d.at(s3d.material(s3d.box("awning_stripe_1", W - 40, 160, 76), *WHITE), y=-220, z=2038))
    parts.append(s3d.at(s3d.material(s3d.box("awning_stripe_2", W - 40, 160, 76), *RED), y=220, z=2038))

    return s3d.assembly("food_taco_street_cart_canopy", *parts)
