"""coffee_table_glass_steel — 1160x600x420 mm minimalist glass-and-steel coffee
table with perimeter frame, inset glass top, walnut lower deck, floor z=0."""
import sand3d as s3d

W, D, H = 1160, 600, 420
STEEL = ("steel", "#2A2E33")
GLASS = ("glass", "#DCEAF0")
WALNUT = ("walnut", "#5A3A22")


def build():
    parts = []
    for sx in (-1, 1):
        for sy in (-1, 1):
            leg = s3d.at(s3d.box(f"steel_leg_{sx}_{sy}", 30, 30, 404),
                         x=sx * 565, y=sy * 285, z=0)
            parts.append(s3d.material(leg, *STEEL))
    for zr in (0, 368):
        parts.append(s3d.material(s3d.at(
            s3d.box(f"long_rail_{zr}", 1110, 30, 30), z=zr), *STEEL))
        for sx in (-1, 1):
            parts.append(s3d.material(s3d.at(
                s3d.box(f"short_rail_{zr}_{sx}", 30, 550, 30),
                x=sx * 565, z=zr), *STEEL))

    glass = s3d.at(s3d.box("tempered_glass_top", 1100, 540, 16), z=404)
    parts.append(s3d.material(glass, *GLASS))

    deck = s3d.at(s3d.box("walnut_display_deck", 1120, 560, 22), z=120)
    parts.append(s3d.material(deck, *WALNUT))
    return s3d.assembly("coffee_table_glass_steel", *parts)
