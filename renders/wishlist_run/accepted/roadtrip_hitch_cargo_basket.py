"""Hitch-mounted rear steel cargo carrier with mesh basket tray and 2-inch shank."""
import sand3d as s3d

STEEL = ("steel", "#26282C")
RUBBER = ("rubber", "#1E2024")


def build():
    parts = []
    # 2-inch square hitch shank seated at z=0 (1520 x 580 x 220)
    shank = s3d.at(s3d.material(s3d.box("hitch_shank", 120, 120, 220), *STEEL), x=-680, z=0)
    pin_hole = s3d.at(s3d.cylinder("hitch_pin_hole", 24, 140), x=-680, y=-70, z=110, rx=90)
    shank = s3d.cut(shank, pin_hole)
    parts.append(shank)

    # Basket tray floor + raised perimeter rail (top at z=220)
    tray_floor = s3d.at(s3d.material(s3d.box("basket_floor", 1280, 560, 24), *STEEL), x=100, z=120)
    parts.append(tray_floor)

    rail_f = s3d.at(s3d.material(s3d.box("basket_rail_front", 1280, 24, 76), *STEEL), x=100, y=-268, z=144)
    rail_b = s3d.at(s3d.material(s3d.box("basket_rail_back", 1280, 24, 76), *STEEL), x=100, y=268, z=144)
    rail_l = s3d.at(s3d.material(s3d.box("basket_rail_left", 24, 560, 76), *STEEL), x=-528, z=144)
    rail_r = s3d.at(s3d.material(s3d.box("basket_rail_right", 24, 560, 76), *STEEL), x=728, z=144)
    parts.extend([rail_f, rail_b, rail_l, rail_r])

    # Cross mesh bars across tray floor
    for i in range(5):
        bx = -420 + i * 260
        bar = s3d.at(s3d.material(s3d.box(f"mesh_bar_{i}", 16, 520, 16), *STEEL), x=bx, z=136)
        parts.append(bar)

    return s3d.assembly("roadtrip_hitch_cargo_basket", *parts)
