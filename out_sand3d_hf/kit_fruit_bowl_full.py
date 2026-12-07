"""Wide flared walnut fruit bowl heaped with chunky low-poly fruit."""
import sand3d as s3d

WALNUT = ("walnut", "#734B2B")
APPLE = ("glossy_plastic", "#C9342C")
BARK = ("bark", "#4E3422")
ORANGE = ("glossy_plastic", "#E67E22")
PEAR = ("glossy_plastic", "#7EA844")
BANANA = ("glossy_plastic", "#F2C938")


def build():
    # Hollowed walnut fruit bowl (280 mm dia x 96 mm, 16-gon)
    bowl_profile = s3d.poly([
        (0, 0),
        (76, 0),
        (140, 96),
        (126, 96),
        (68, 16),
        (0, 16),
    ])
    with s3d.facets(16):
        bowl = s3d.at(
            s3d.material(s3d.revolve("walnut_fruit_bowl", bowl_profile, angle=360), *WALNUT),
            z=0,
        )
    parts = [bowl]

    # 3 crimson apples with tiny bark stems resting inside bowl
    with s3d.facets(8):
        for i, (ax, ay, az) in enumerate(((-46, -24, 16), (46, -24, 16), (0, 42, 16))):
            apple = s3d.at(s3d.material(s3d.sphere(f"crimson_apple_{i}", 66), *APPLE), x=ax, y=ay, z=az)
            stem = s3d.at(s3d.material(s3d.box(f"apple_stem_{i}", 10, 10, 18), *BARK), x=ax, y=ay, z=az + 60)
            parts.extend([apple, stem])

        # 2 orange spheres
        for i, (ox, oy, oz) in enumerate(((-36, 18, 66), (38, 16, 66))):
            orange = s3d.at(s3d.material(s3d.sphere(f"orange_{i}", 68), *ORANGE), x=ox, y=oy, z=oz)
            parts.append(orange)

        # 1 green pear
        pear = s3d.at(s3d.material(s3d.cone("green_pear", 58, 76, d2=30), *PEAR), x=0, y=-4, z=76)
        parts.append(pear)

    # 3-banana curved yellow bunch draped over rim (top at z=175, overlapping each other)
    for i, bx in enumerate((-22, 0, 22)):
        banana = s3d.at(
            s3d.material(s3d.box(f"banana_{i}", 28, 114, 24), *BANANA),
            x=bx,
            y=-48,
            z=116,
            rx=46,
        )
        parts.append(banana)

    return s3d.assembly("kit_fruit_bowl_full", *parts)
