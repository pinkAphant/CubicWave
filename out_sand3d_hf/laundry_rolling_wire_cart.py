"""Laundromat rolling chrome wire basket cart with overhead garment-hanger rack."""
import sand3d as s3d

RUBBER = ("rubber", "#1D1F22")
CHROME = ("chrome", "#D2D8DE")
BLUE = ("fabric", "#4B7CB0")
CORAL = ("fabric", "#D86A5A")


def build():
    parts = []
    # 4 caster wheels at z=0 (spans y=-270..+270 = 540 mm)
    with s3d.facets(8):
        for sx in (-1, 1):
            for sy in (-1, 1):
                cy = -238 if sy < 0 else 270
                caster = s3d.at(
                    s3d.material(s3d.cylinder(f"caster_{sx}_{sy}", 80, 32), *RUBBER),
                    x=sx * 290,
                    y=cy,
                    z=40,
                    rx=90,
                )
                parts.append(caster)

    # Base frame rails
    for sy in (-1, 1):
        parts.append(s3d.at(s3d.material(s3d.box(f"base_rail_y_{sy}", 620, 28, 28), *RUBBER), y=sy * 230, z=80))
    for sx in (-1, 1):
        parts.append(s3d.at(s3d.material(s3d.box(f"base_rail_x_{sx}", 28, 432, 28), *RUBBER), x=sx * 296, z=80))

    # 4 lower support posts up to basket (z=108..460)
    for sx in (-1, 1):
        for sy in (-1, 1):
            parts.append(s3d.at(s3d.material(s3d.box(f"lower_post_{sx}_{sy}", 24, 24, 352), *CHROME), x=sx * 296, y=sy * 230, z=108))

    # Open-ribbed chrome wire basket tub (660 x 500 x 320 at z=460..780)
    for z_rim in (460, 610, 760):
        parts.append(s3d.at(s3d.material(s3d.box(f"basket_rim_f_{z_rim}", 660, 16, 20), *CHROME), y=-242, z=z_rim))
        parts.append(s3d.at(s3d.material(s3d.box(f"basket_rim_b_{z_rim}", 660, 16, 20), *CHROME), y=242, z=z_rim))
        parts.append(s3d.at(s3d.material(s3d.box(f"basket_rim_l_{z_rim}", 16, 468, 20), *CHROME), x=-322, z=z_rim))
        parts.append(s3d.at(s3d.material(s3d.box(f"basket_rim_r_{z_rim}", 16, 468, 20), *CHROME), x=322, z=z_rim))

    for sx in (-1, 1):
        for sy in (-1, 1):
            parts.append(s3d.at(s3d.material(s3d.box(f"basket_corner_{sx}_{sy}", 16, 16, 280), *CHROME), x=sx * 316, y=sy * 236, z=480))

    # Basket floor wire slats spanning into side rims
    for i in range(4):
        parts.append(s3d.at(s3d.material(s3d.box(f"basket_floor_slat_{i}", 636, 24, 16), *CHROME), y=-150 + i * 100, z=460))

    # Folded blue and coral laundry bundles resting on slats
    parts.append(s3d.at(s3d.material(s3d.box("laundry_bundle_blue_1", 260, 340, 130), *BLUE), x=-140, z=472))
    parts.append(s3d.at(s3d.material(s3d.box("laundry_bundle_coral_1", 260, 320, 140), *CORAL), x=140, z=472))
    parts.append(s3d.at(s3d.material(s3d.box("laundry_bundle_blue_2", 220, 280, 90), *BLUE), x=120, z=606))

    # Twin tubular chrome uprights arching over top at z=1740 as hanger bar
    for sx in (-1, 1):
        parts.append(s3d.at(s3d.material(s3d.box(f"rack_upright_{sx}", 28, 28, 966), *CHROME), x=sx * 326, z=750))
    parts.append(s3d.at(s3d.material(s3d.box("hanger_bar_top", 680, 28, 28), *CHROME), z=1712))

    return s3d.assembly("laundry_rolling_wire_cart", *parts)
