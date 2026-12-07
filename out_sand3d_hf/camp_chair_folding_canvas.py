"""camp_chair_folding_canvas — 760x620x920 mm X-frame folding canvas camp chair.

Four crossed tubular aluminium scissor legs (facets(8), d=24) with black foot
caps at z=0, rear backrest posts to z=920, forest-green fabric seat sling at
z=430, reclined backrest panel, twin strap armrests with a recessed cylindrical
cupholder pocket in the right armrest. Dynamic physics prop (4 kg).
"""
import sand3d as s3d

ALU = ("aluminium", "#B9C0C7")
PLASTIC = ("plastic", "#2A2D31")
GREEN = ("fabric", "#3F6B4F")

PIECE_META = {
    "dynamic_root": True,
    "root_node": "leg_front_west",
    "mass_kg": {"leg_front_west": 4.0},
    "root_extras": {"propRole": "camp_chair", "socketType": "seat", "contactDots": []},
}


def build():
    parts = []

    # crossed scissor legs: front pair inboard, rear pair outboard
    for side, xc in (("west", -292), ("east", 292)):
        with s3d.facets(8):
            leg_f = s3d.cylinder(f"leg_front_{side}", 24, 651)
        leg_f = s3d.at(leg_f, rx=47.5, x=xc, y=285, z=9)
        parts.append(s3d.material(leg_f, *ALU))
    for side, xc in (("west", -308), ("east", 308)):
        with s3d.facets(8):
            leg_r = s3d.cylinder(f"leg_rear_{side}", 24, 651)
        leg_r = s3d.at(leg_r, rx=-47.5, x=xc, y=-285, z=9)
        parts.append(s3d.material(leg_r, *ALU))

    # backrest posts rising from the rear seat corners to z=920
    for side, xc in (("west", -308), ("east", 308)):
        with s3d.facets(8):
            post = s3d.cylinder(f"backrest_post_{side}", 24, 501)
        post = s3d.at(post, rx=5, x=xc, y=-250, z=420)
        parts.append(s3d.material(post, *ALU))

    # black plastic foot caps seated at z=0 under each leg foot
    for tag, xc, yc in (("fw", -292, 293), ("fe", 292, 293), ("rw", -308, -293), ("re", 308, -293)):
        with s3d.facets(8):
            cap = s3d.cylinder(f"foot_cap_{tag}", 34, 24)
        parts.append(s3d.material(s3d.at(cap, x=xc, y=yc, z=0), *PLASTIC))

    # cross pivot bolts at the scissor crossing (y=0, z=270)
    with s3d.facets(8):
        for side, x0 in (("west", -324), ("east", 276)):
            bolt = s3d.cylinder(f"pivot_{side}", 20, 48)
            bolt = s3d.at(bolt, ry=90, x=x0, y=0, z=270)
            parts.append(s3d.material(bolt, *PLASTIC))

    # seat sling with a gentle sag panel beneath
    seat = s3d.box("seat_sling", 640, 540, 22)
    parts.append(s3d.material(s3d.at(seat, x=0, y=0, z=430), *GREEN))
    sag = s3d.box("seat_sling_sag", 560, 420, 14)
    parts.append(s3d.material(s3d.at(sag, x=0, y=0, z=418), *GREEN))

    # reclined backrest fabric panel
    back = s3d.box("backrest_panel", 620, 20, 420)
    back = s3d.at(back, rx=8, x=0, y=-240, z=490)
    parts.append(s3d.material(back, *GREEN))

    # twin fabric-strap armrests on short posts
    for side, xc in (("west", -340), ("east", 340)):
        with s3d.facets(8):
            ap = s3d.cylinder(f"armrest_post_{side}", 22, 174)
        parts.append(s3d.material(s3d.at(ap, x=xc * 0.956, y=-160, z=446), *ALU))
        arm = s3d.box(f"armrest_{side}", 80, 480, 24)
        parts.append(s3d.material(s3d.at(arm, x=xc, y=-20, z=616), *GREEN))

    # recessed cylindrical cupholder pocket in the right armrest
    with s3d.facets(12):
        cup = s3d.tube("cupholder_pocket", 96, 74, 70)
    parts.append(s3d.material(s3d.at(cup, x=330, y=120, z=556), *PLASTIC))

    return s3d.assembly("camp_chair_folding_canvas", *parts)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/camp_chair_folding_canvas.glb")
