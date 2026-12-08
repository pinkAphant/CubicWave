"""Beat-up pizza delivery hatchback with mismatched fender and glowing roof wedge."""
import sand3d as s3d

BODY_RED = ("painted_metal", "#C84428")
FENDER_BLUE = ("painted_metal", "#647888")
TIRE = ("rubber", "#1E2024")
STEELIE = ("steel", "#B8BCC2")
GLASS = ("glass", "#283848")
PIZZA_GLOW = ("light", "#FFE468")
CHROME = ("chrome", "#D0D6DC")

WHEEL_D = 620
WHEEL_W = 220


def _hull_section(w_bot, w_waist, w_top, z_bot, z_waist, z_top):
    return s3d.at(
        s3d.rect(w_bot, 1),
        z=z_bot,
    )


def build():
    parts = []
    # 4 steelie wheels seated at z=0
    with s3d.facets(14):
        for wx in (-740, 740):
            for wy in (-1240, 1240):
                tire = s3d.at(
                    s3d.material(s3d.cylinder(f"tire_{wx}_{wy}", WHEEL_D, WHEEL_W), *TIRE),
                    x=wx - WHEEL_W // 2,
                    y=wy,
                    z=WHEEL_D // 2,
                    ry=90,
                )
                hub = s3d.at(
                    s3d.material(s3d.cylinder(f"steelie_{wx}_{wy}", 380, WHEEL_W + 16), *STEELIE),
                    x=wx - WHEEL_W // 2 - 8,
                    y=wy,
                    z=WHEEL_D // 2,
                    ry=90,
                )
                parts.extend([tire, hub])

    # Lower hatchback body (z=220..860)
    lower_body = s3d.at(
        s3d.material(s3d.box("hatchback_lower_body", 1680, 3920, 640), *BODY_RED),
        z=220,
    )
    # Mismatched left front fender patch
    fender_patch = s3d.at(
        s3d.material(s3d.box("mismatched_left_fender", 24, 780, 360), *FENDER_BLUE),
        x=-832,
        y=-1180,
        z=320,
    )
    # Front & rear bumpers
    front_bmp = s3d.at(
        s3d.material(s3d.box("front_bumper", 1640, 120, 180), *TIRE),
        y=-1940,
        z=240,
    )
    rear_bmp = s3d.at(
        s3d.material(s3d.box("rear_bumper", 1640, 120, 180), *TIRE),
        y=1940,
        z=240,
    )
    parts.extend([lower_body, fender_patch, front_bmp, rear_bmp])

    # Greenhouse cabin (z=860..1420)
    cabin = s3d.at(
        s3d.material(s3d.box("hatchback_cabin", 1520, 2080, 560), *BODY_RED),
        y=240,
        z=860,
    )
    windshield = s3d.at(
        s3d.material(s3d.box("windshield_glass", 1380, 24, 420), *GLASS),
        y=-810,
        z=900,
    )
    side_glass_l = s3d.at(
        s3d.material(s3d.box("side_glass_l", 24, 1760, 380), *GLASS),
        x=-764,
        y=240,
        z=920,
    )
    side_glass_r = s3d.at(
        s3d.material(s3d.box("side_glass_r", 24, 1760, 380), *GLASS),
        x=764,
        y=240,
        z=920,
    )
    parts.extend([cabin, windshield, side_glass_l, side_glass_r])

    # Glowing roof pizza-topper wedge (z=1420..1480)
    roof_wedge = s3d.at(
        s3d.material(s3d.wedge("pizza_roof_wedge", 420, 420, 60), *PIZZA_GLOW),
        y=240,
        z=1420,
    )
    parts.append(roof_wedge)

    # Headlights & taillights
    for hx in (-620, 620):
        hl = s3d.at(
            s3d.material(s3d.box(f"headlight_{hx}", 220, 60, 140), *PIZZA_GLOW),
            x=hx,
            y=-1950,
            z=580,
        )
        tl = s3d.at(
            s3d.material(s3d.box(f"taillight_{hx}", 220, 60, 140), *("light", "#E03028")),
            x=hx,
            y=1950,
            z=580,
        )
        parts.extend([hl, tl])

    return s3d.assembly("roadtrip_hatchback_pizza_car", *parts)
