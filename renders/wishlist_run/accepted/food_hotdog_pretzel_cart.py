"""Classic sidewalk hotdog and pretzel pushcart with umbrella."""
import sand3d as s3d

STEEL = ("steel", "#DCE2E8")
GLASS = ("glass", "#E6F4FA")
RUBBER = ("rubber", "#1E2024")
FABRIC_BLUE = ("fabric", "#2A68C8")
FABRIC_YEL = ("fabric", "#FFCA3A")
CHROME = ("chrome", "#CFD6DC")


def build():
    parts = []
    # Pneumatic wheels seated at z=0
    with s3d.facets(12):
        for i, wx in enumerate((-620, 620)):
            wheel = s3d.at(
                s3d.material(s3d.cylinder(f"cart_wheel_{i}", 260, 56), *RUBBER),
                x=wx,
                y=290,
                z=130,
                rx=90,
            )
            parts.append(wheel)

    # Steel cart body (1320 x 560 x 760 at z=130..890)
    cart_body = s3d.at(s3d.material(s3d.box("cart_body", 1320, 560, 760), *STEEL), z=130)
    parts.append(cart_body)

    # Twin steam wells on top
    with s3d.facets(8):
        for i, sx in enumerate((-320, -120)):
            well = s3d.at(
                s3d.material(s3d.cylinder(f"steam_well_{i}", 140, 90), *CHROME),
                x=sx,
                y=-80,
                z=890,
            )
            parts.append(well)

    # Glass pretzel warmer box on right
    warmer = s3d.at(s3d.material(s3d.box("pretzel_warmer", 420, 360, 320), *GLASS), x=340, z=890)
    parts.append(warmer)

    # Handlebars at -X end
    for i, hy in enumerate((-220, 220)):
        post = s3d.at(s3d.material(s3d.box(f"handle_post_{i}", 40, 40, 240), *CHROME), x=-680, y=hy, z=760)
        parts.append(post)
    handlebar = s3d.at(s3d.material(s3d.box("handlebar", 40, 480, 40), *CHROME), x=-680, z=980)
    parts.append(handlebar)

    # Striped umbrella on pole at +X end (top at z=2240)
    with s3d.facets(8):
        pole = s3d.at(
            s3d.material(s3d.cylinder("umbrella_pole", 44, 1350), *CHROME),
            x=580,
            y=180,
            z=890,
        )
        parts.append(pole)

    with s3d.facets(8):
        umb_blue = s3d.at(
            s3d.material(s3d.cone("umbrella_blue", 760, 220, d2=80), *FABRIC_BLUE),
            x=580,
            y=180,
            z=2020,
        )
        umb_yel = s3d.at(
            s3d.material(s3d.cone("umbrella_yel", 520, 120, d2=80), *FABRIC_YEL),
            x=580,
            y=180,
            z=2120,
        )
        parts.extend([umb_blue, umb_yel])

    return s3d.assembly("food_hotdog_pretzel_cart", *parts)
