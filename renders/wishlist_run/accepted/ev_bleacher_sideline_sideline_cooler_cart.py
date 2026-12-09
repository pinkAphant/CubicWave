"""Wheeled steel sideline hydration cart with twin orange coolers, cup dispenser, and towel rack."""
import sand3d as s3d

STEEL = ("steel", "#C4CCD4")
ORANGE = ("plastic", "#E86820")
WHITE = ("plastic", "#F2F2EE")
BLUE = ("plastic", "#2A68B0")
RUBBER = ("rubber", "#22252A")

W, D, H = 1250, 680, 1080


def build():
    parts = []
    # 4 caster wheels at z=0..120 (ry=90 centers Z at z_arg)
    with s3d.facets(8):
        for wx in (-520, 520):
            for wy in (-240, 240):
                parts.append(s3d.at(s3d.material(s3d.cylinder(f"caster_{wx}_{wy}", 120, 48), *RUBBER), x=wx - 24, y=wy, z=60, ry=90))

    # Steel cart chassis frame (1250 x 680)
    chassis = s3d.at(s3d.material(s3d.box("cart_chassis", 1250, 680, 48), *STEEL), z=100)
    parts.append(chassis)

    # Two 10-gallon orange coolers seated on chassis
    for cx in (-320, 120):
        parts.append(s3d.at(s3d.material(s3d.box(f"cooler_{cx}", 420, 480, 420), *ORANGE), x=cx, y=0, z=148))
        parts.append(s3d.at(s3d.material(s3d.box(f"cooler_lid_{cx}", 430, 490, 36), *WHITE), x=cx, y=0, z=568))

    # Cup dispenser tower on right (+X)
    parts.append(s3d.at(s3d.material(s3d.box("cup_dispenser", 220, 260, 520), *BLUE), x=460, y=0, z=148))
    parts.append(s3d.at(s3d.material(s3d.box("cup_disp_top", 240, 280, 40), *WHITE), x=460, y=0, z=668))

    # Towel rack uprights + crossbar reaching z=1080
    for tx in (-560, 560):
        parts.append(s3d.at(s3d.material(s3d.box(f"rack_post_{tx}", 40, 40, 932), *STEEL), x=tx, y=280, z=148))
    parts.append(s3d.at(s3d.material(s3d.box("towel_crossbar", 1160, 36, 36), *STEEL), x=0, y=280, z=1044))

    return s3d.assembly("ev_bleacher_sideline_sideline_cooler_cart", *parts)
