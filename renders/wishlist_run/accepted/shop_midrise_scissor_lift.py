"""Mid-rise hydraulic scissor car lift with twin platforms and power cart."""
import sand3d as s3d

BLUE = ("painted_metal", "#2E5896")
STEEL = ("steel", "#282C30")
RUBBER = ("rubber", "#1E2024")
CHROME = ("chrome", "#D2D8DE")

W, D, H = 1880, 2140, 960


def build():
    parts = []
    # Twin floor base rails at z=0..40
    for side, sx in [("left", -1), ("right", 1)]:
        base_rail = s3d.at(
            s3d.material(s3d.box(f"base_rail_{side}", 140, D, 40), *BLUE),
            x=sx * 780,
            y=0,
            z=0,
        )
        parts.append(base_rail)

    # Crossed steel scissor legs (static lower pair)
    for side, sx in [("left", -1), ("right", 1)]:
        for diag, (ry, cx) in enumerate([(32, sx * 620), (-32, sx * 620)]):
            leg = s3d.at(
                s3d.material(s3d.box(f"scissor_leg_{side}_{diag}", 44, 120, 760), *STEEL),
                x=cx,
                y=0,
                z=40,
                ry=ry,
            )
            parts.append(leg)

    # Twin upper pad platforms on prismatic joint `lift_raise`
    plat_l = s3d.at(s3d.material(s3d.box("platform_left", 420, 1680, 60), *BLUE), x=-620, y=0, z=720)
    plat_r = s3d.at(s3d.material(s3d.box("platform_right", 420, 1680, 60), *BLUE), x=620, y=0, z=720)
    cross_beam = s3d.at(s3d.material(s3d.box("platform_cross_beam", 1660, 180, 50), *BLUE), x=0, y=0, z=725)
    upper_group = s3d.group("lift_upper_group", plat_l, plat_r, cross_beam)

    lift_joint = s3d.joint(
        "lift_raise",
        upper_group,
        on=s3d.bbox(parts[0], "+Z"),
        kind="prismatic",
        axis="+Z",
        range=(0, 420),
    )
    parts.append(upper_group)

    # Mobile power-unit cart seated at z=0 on +Y end
    cart_base = s3d.at(s3d.material(s3d.box("power_cart_base", 360, 420, 40), *STEEL), x=0, y=840, z=0)
    cart_body = s3d.at(s3d.material(s3d.box("power_cart_body", 320, 360, 560), *BLUE), x=0, y=840, z=40)
    with s3d.facets(10):
        cart_motor = s3d.at(s3d.material(s3d.cylinder("power_cart_motor", 180, 220), *CHROME), x=0, y=840, z=600)
    parts.extend([cart_base, cart_body, cart_motor])

    return s3d.assembly("shop_midrise_scissor_lift", *parts)
