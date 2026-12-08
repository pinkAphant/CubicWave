"""Hardware-store lumber flatbed cart with tall pipe handle and stake pockets."""
import sand3d as s3d

ORANGE = ("painted_metal", "#D86224")
RUBBER = ("rubber", "#222428")
STEEL = ("brushed_steel", "#A6ACB2")

W, D, H = 760, 1480, 1080


def build():
    parts = []
    # Four heavy rubber caster wheels (d=200, z=0..200)
    with s3d.facets(10):
        for wx in (-290, 290):
            for wy in (-560, 560):
                parts.append(s3d.at(s3d.material(s3d.cylinder(f"caster_{wx}_{wy}", 200, 64), *RUBBER), x=wx - 32, y=wy, z=100, ry=90))

    # Steel underframe chassis (z=180..220)
    parts.append(s3d.at(s3d.material(s3d.box("chassis_frame", 680, 1380, 40), *ORANGE), z=180))

    # Painted metal deck (z=220..260)
    parts.append(s3d.at(s3d.material(s3d.box("flatbed_deck", W, D, 40), *ORANGE), z=220))

    # Side stake pockets along -X edge
    for sy in (-520, -180, 180, 520):
        parts.append(s3d.at(s3d.material(s3d.box(f"stake_pocket_{sy}", 44, 120, 160), *ORANGE), x=-358, y=sy, z=260))

    # Tall vertical pipe handle at +Y end (z=220..1080)
    with s3d.facets(8):
        for hx in (-280, 280):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"handle_post_{hx}", 36, 860), *ORANGE), x=hx, y=680, z=220))
        parts.append(s3d.at(s3d.material(s3d.cylinder("handle_crossbar", 36, 596), *ORANGE), x=-298, y=680, z=1062, ry=90))

    return s3d.assembly("cart_warehouse_flatbed_lumber", *parts)
