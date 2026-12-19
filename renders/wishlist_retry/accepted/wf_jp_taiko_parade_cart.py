"""Wheeled taiko drum parade cart with lantern arch."""
import sand3d as s3d

WOOD = ("walnut", "#5A3820")
RED = ("painted_metal", "#A61C1C")
GOLD = ("brass", "#D4A446")
DRUM_SKIN = ("fabric", "#E8DCC4")
LANTERN = ("light", "#FFAA33")

WIDTH = 2200
DEPTH = 1100
HEIGHT = 1750


def build():
    parts = []
    # 4 wooden wheels at z=0..480 (ry=90 centers Z at 0, so translate z=240)
    with s3d.facets(12):
        for wx in (-920, 920):
            for wy in (-420, 420):
                wheel = s3d.at(
                    s3d.material(s3d.cylinder(f"cart_wheel_{wx}_{wy}", 480, 90), *WOOD),
                    x=wx,
                    y=wy,
                    z=240,
                    ry=90,
                )
                parts.append(wheel)

    # Painted metal chassis frame (z=240..420)
    chassis = s3d.at(
        s3d.material(s3d.box("cart_chassis", WIDTH, DEPTH, 180), *RED),
        z=240,
    )
    parts.append(chassis)

    # Giant 1100 mm barrel drum lying on its side (axis along Y, z=420..1520)
    with s3d.facets(16):
        drum_body = s3d.at(
            s3d.material(s3d.cylinder("taiko_drum_body", 1100, 860), *RED),
            x=-200,
            y=430,
            z=970,
            rx=90,
        )
        parts.append(drum_body)

        for dy in (-440, 420):
            drum_head = s3d.at(
                s3d.material(s3d.cylinder(f"taiko_drum_head_{dy}", 1100, 40), *DRUM_SKIN),
                x=-200,
                y=dy,
                z=970,
                rx=90,
            )
            parts.append(drum_head)

    # Lantern arch over the drum (z=1520..1750)
    for px in (-650, 250):
        post = s3d.at(
            s3d.material(s3d.box(f"arch_post_{px}", 80, 80, 150), *GOLD),
            x=px,
            y=0,
            z=420,
        )
        parts.append(post)

    arch_beam = s3d.at(
        s3d.material(s3d.box("arch_beam", 980, 100, 80), *GOLD),
        x=-200,
        y=0,
        z=570,
    )
    parts.append(arch_beam)

    with s3d.facets(8):
        lantern = s3d.at(
            s3d.material(s3d.sphere("parade_lantern", 150), *LANTERN),
            x=-200,
            y=0,
            z=650,
        )
        parts.append(lantern)

    return s3d.assembly("wf_jp_taiko_parade_cart", *parts)
