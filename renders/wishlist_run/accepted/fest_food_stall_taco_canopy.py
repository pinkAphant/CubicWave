"""Metric 2400x1600x2400 mm pop-up street-food festival taco stand booth seated at z=0: aluminium 4-post canopy tent in orange velvet, folding stainless prep counter with chafing pans, condiment squeeze bottles, and menu A-board."""
import sand3d as s3d

ALU = ("aluminium", "#C8D0D8")
ORANGE = ("velvet", "#F97316")
STEEL = ("brushed_steel", "#B8C0C8")
BOTTLE = ("plastic", "#E63946")
CHALK = ("painted_metal", "#22262C")
WARM = ("light", "#FFE45E")

W, D, H = 2400, 1600, 2400


def build():
    parts = []
    # 4-post canopy tent
    for sx in (-1, 1):
        for sy in (-1, 1):
            post = s3d.at(s3d.box(f"canopy_post_{sx}_{sy}", 60, 60, 2100),
                          x=sx * (W / 2 - 40), y=sy * (D / 2 - 40), z=0)
            parts.append(s3d.material(post, *ALU))
    skirt = s3d.at(s3d.box("counter_skirt", W - 120, D - 120, 860), z=0)
    parts.append(s3d.material(skirt, *ORANGE))
    counter = s3d.at(s3d.box("prep_counter", W - 40, D - 40, 60), z=860)
    parts.append(s3d.material(counter, *STEEL))
    # pitched canopy roof
    roof = s3d.at(s3d.wedge("canopy_roof", W, D, 300, top=400), z=H - 300)
    parts.append(s3d.material(roof, *ORANGE))
    # chafing pans on the counter
    for i in range(3):
        pan = s3d.at(s3d.box(f"chafing_pan_{i}", 340, 260, 120),
                     x=-600 + i * 420, y=100, z=920)
        parts.append(s3d.material(pan, *STEEL))
    # condiment squeeze bottles
    for i in range(4):
        with s3d.facets(8):
            bottle = s3d.at(s3d.cylinder(f"squeeze_bottle_{i}", 70, 200),
                            x=300 + i * 110, y=-200, z=920)
        parts.append(s3d.material(bottle, *BOTTLE))
    # menu A-board leaning at the front
    board = s3d.at(s3d.box("menu_aboard", 500, 40, 900), x=-700, y=-D / 2 + 120,
                   z=0, rx=-8)
    parts.append(s3d.material(board, *CHALK))
    # warm light strip under the canopy front edge
    strip = s3d.at(s3d.box("canopy_light_strip", W - 200, 40, 40), y=-(D / 2 - 60),
                   z=H - 340)
    parts.append(s3d.material(strip, *WARM))
    return s3d.assembly("fest_food_stall_taco_canopy", *parts)
