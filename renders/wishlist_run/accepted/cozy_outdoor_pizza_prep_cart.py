"""Rolling stainless-and-teak outdoor BBQ prep cart with spice rack and towel bar."""
import sand3d as s3d

OAK = ("oak", "#9C6B3B")
STEEL = ("steel", "#23262C")
RUBBER = ("rubber", "#1E2024")
BRASS = ("brass", "#D8A84E")

W, D, H = 980, 560, 880


def build():
    parts = []
    # 4 caster wheels at z=0..90 (rx=90 centers Z at z_arg)
    with s3d.facets(8):
        for wx in (-410, 410):
            for wy in (-210, 210):
                wheel = s3d.at(
                    s3d.material(s3d.cylinder(f"cart_wheel_{wx}_{wy}", 90, 36), *RUBBER),
                    x=wx - 18,
                    y=wy,
                    z=45,
                    rx=90,
                )
                parts.append(wheel)

    # Steel tubular frame uprights (z=90..800)
    for px in (-440, 440):
        for py in (-230, 230):
            post = s3d.at(
                s3d.material(s3d.box(f"cart_post_{px}_{py}", 32, 32, 710), *STEEL),
                x=px,
                y=py,
                z=90,
            )
            parts.append(post)

    # Lower steel shelf (z=220..244)
    lower_shelf = s3d.at(
        s3d.material(s3d.box("cart_lower_shelf", 880, 460, 24), *STEEL),
        x=0,
        y=0,
        z=220,
    )
    parts.append(lower_shelf)

    # Thick oak butcher-block top (z=800..880)
    butcher_top = s3d.at(
        s3d.material(s3d.box("oak_butcher_top", W, D, 80), *OAK),
        x=0,
        y=0,
        z=800,
    )
    parts.append(butcher_top)

    # Front brass towel bar
    with s3d.facets(8):
        towel_bar = s3d.at(
            s3d.material(s3d.cylinder("brass_towel_bar", 20, 640), *BRASS),
            x=-320,
            y=-270,
            z=720,
            ry=90,
        )
        parts.append(towel_bar)

    # Side spice rack shelf on +X end (x=440..540)
    spice_shelf = s3d.at(
        s3d.material(s3d.box("spice_rack_shelf", 100, 380, 24), *OAK),
        x=490,
        y=0,
        z=620,
    )
    parts.append(spice_shelf)

    return s3d.assembly("cozy_outdoor_pizza_prep_cart", *parts)
