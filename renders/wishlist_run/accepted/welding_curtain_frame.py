"""Rolling amber-vinyl welding safety screen frame with casters."""
import sand3d as s3d

STEEL = ("steel", "#45494E")
AMBER = ("glass", "#D46A22")
RUBBER = ("rubber", "#222428")

WIDTH = 1850
DEPTH = 580
HEIGHT = 1980


def build():
    parts = []
    # 4 caster wheels at z=0..120 (ry=90 centers Z at z_arg)
    with s3d.facets(8):
        for wx in (-820, 820):
            for wy in (-220, 220):
                wheel = s3d.at(
                    s3d.material(s3d.cylinder(f"caster_wheel_{wx}_{wy}", 120, 48), *RUBBER),
                    x=wx - 24,
                    y=wy,
                    z=60,
                    ry=90,
                )
                parts.append(wheel)

    # Base steel skid frame at z=120..160
    base_front = s3d.at(s3d.material(s3d.box("base_rail_front", WIDTH, 44, 40), *STEEL), x=0, y=-268, z=120)
    base_back = s3d.at(s3d.material(s3d.box("base_rail_back", WIDTH, 44, 40), *STEEL), x=0, y=268, z=120)
    base_l = s3d.at(s3d.material(s3d.box("base_rail_left", 44, DEPTH, 40), *STEEL), x=-903, y=0, z=120)
    base_r = s3d.at(s3d.material(s3d.box("base_rail_right", 44, DEPTH, 40), *STEEL), x=903, y=0, z=120)
    parts.extend([base_front, base_back, base_l, base_r])

    # 4 vertical square-tube posts (z=160..1940)
    for px in (-903, 903):
        for py in (-268, 268):
            post = s3d.at(
                s3d.material(s3d.box(f"frame_post_{px}_{py}", 44, 44, 1820), *STEEL),
                x=px,
                y=py,
                z=160,
            )
            parts.append(post)

    # Top crossbeams at z=1940..1980
    top_front = s3d.at(s3d.material(s3d.box("top_rail_front", WIDTH, 44, 40), *STEEL), x=0, y=-268, z=1940)
    top_back = s3d.at(s3d.material(s3d.box("top_rail_back", WIDTH, 44, 40), *STEEL), x=0, y=268, z=1940)
    top_l = s3d.at(s3d.material(s3d.box("top_rail_left", 44, DEPTH, 40), *STEEL), x=-903, y=0, z=1940)
    top_r = s3d.at(s3d.material(s3d.box("top_rail_right", 44, DEPTH, 40), *STEEL), x=903, y=0, z=1940)
    parts.extend([top_front, top_back, top_l, top_r])

    # Translucent amber UV-filtering vinyl curtain sheet (1760 x 24 x 1740 at z=180..1920)
    curtain = s3d.at(
        s3d.material(s3d.box("amber_vinyl_curtain", 1760, 24, 1740), *AMBER),
        x=0,
        y=0,
        z=180,
    )
    parts.append(curtain)

    return s3d.assembly("welding_curtain_frame", *parts)
