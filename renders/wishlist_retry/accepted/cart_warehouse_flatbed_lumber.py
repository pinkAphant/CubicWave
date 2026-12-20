"""Hardware-store lumber flatbed cart with tall pipe handle and stake pockets."""
import sand3d as s3d

ORANGE = ("painted_metal", "#D86224")
RUBBER = ("rubber", "#222428")
STEEL = ("brushed_steel", "#8C9298")

W, D, H = 760, 1480, 1080


def build():
    parts = []
    # 4 heavy rubber caster wheels (d=160, z=0..160)
    with s3d.facets(10):
        for sx in (-1, 1):
            for sy in (-1, 1):
                wheel = s3d.at(s3d.material(s3d.cylinder(f"caster_{sx}_{sy}", 160, 64), *RUBBER), x=sx * 290, y=sy * 520, z=80, ry=90)
                fork = s3d.at(s3d.material(s3d.box(f"caster_fork_{sx}_{sy}", 76, 80, 120), *STEEL), x=sx * 290, y=sy * 520, z=120)
                parts.extend([wheel, fork])

    # Orange steel deck (z=220..260)
    deck = s3d.at(s3d.material(s3d.box("flatbed_deck", W, D, 40), *ORANGE), z=220)
    parts.append(deck)

    # Side stake pockets along -X edge
    for sy in (-1, 1):
        pocket = s3d.at(s3d.material(s3d.box(f"stake_pocket_{sy}", 40, 120, 160), *ORANGE), x=-360, y=sy * 480, z=260)
        parts.append(pocket)

    # Tall vertical pipe handle at +Y end (z=260..1080)
    with s3d.facets(8):
        for sx in (-1, 1):
            post = s3d.at(s3d.material(s3d.cylinder(f"handle_post_{sx}", 40, 820), *ORANGE), x=sx * 320, y=680, z=260)
            parts.append(post)
        crossbar = s3d.at(s3d.material(s3d.cylinder("handle_crossbar", 40, 680), *ORANGE), x=-340, y=680, z=1060, ry=90)
        parts.append(crossbar)

    return s3d.assembly("cart_warehouse_flatbed_lumber", *parts)
