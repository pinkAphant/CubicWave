"""Neapolitan street festival wood-fired pizza booth seated at z=0: concrete brick-domed portable oven on cart with pine peel rack."""
import sand3d as s3d

CONCRETE = ("concrete", "#C86438")
PINE = ("pine", "#C49B63")
STEEL = ("brushed_steel", "#AEB6BE")
EMBER = ("light", "#FF6B1A")


def build():
    parts = []
    # Portable oven cart frame at z=0..760
    for sx in (-520, 520):
        for sy in (-320, 320):
            parts.append(s3d.at(s3d.material(s3d.box(f"cart_leg_{sx}_{sy}", 56, 56, 720), *STEEL), x=sx, y=sy, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("cart_shelf", 1120, 680, 44), *STEEL), z=240))
    parts.append(s3d.at(s3d.material(s3d.box("cart_top", 1180, 720, 56), *STEEL), z=720))

    # Brick-domed portable oven (1080 x 680 x 1020)
    oven_body = s3d.at(s3d.material(s3d.box("oven_body", 1080, 680, 620), *CONCRETE), z=776)
    parts.append(oven_body)
    with s3d.facets(12):
        dome = s3d.at(s3d.material(s3d.dome("oven_dome", 1040, 420), *CONCRETE), z=1396)
        parts.append(dome)
    parts.append(s3d.at(s3d.material(s3d.box("oven_mouth", 420, 80, 320), *EMBER), x=0, y=-340, z=920))
    parts.append(s3d.at(s3d.material(s3d.box("oven_chimney", 180, 180, 340), *CONCRETE), x=320, y=120, z=1810))

    # Side pine peel rack holding 3 pizza peels
    rack = s3d.at(s3d.material(s3d.box("peel_rack", 120, 680, 1100), *PINE), x=665, y=0, z=0)
    parts.append(rack)
    for i, py in enumerate((-200, 0, 200)):
        parts.append(s3d.at(s3d.material(s3d.box(f"peel_{i}", 24, 260, 420), *PINE), x=713, y=py, z=620))

    return s3d.assembly("wf_italian_pizza_peel_arch", *parts)
