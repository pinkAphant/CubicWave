"""Arcade ticket-redemption glass prize showcase counter (1800x680x1020mm)."""
import sand3d as s3d

PURPLE = ("painted_metal", "#4A2C7A")
ALU = ("aluminium", "#C4CCD2")
GLASS = ("glass", "#E0F2F6")
PLUSH_RED = ("velvet", "#D93B3B")
PLUSH_TEAL = ("velvet", "#2F9E9E")
PLUSH_GOLD = ("plastic", "#F0C234")


def build():
    pedestal = s3d.at(
        s3d.material(s3d.box("kick_pedestal", 1800, 670, 240), *PURPLE),
        x=0,
        y=-5,
        z=0,
    )

    # 4 corner aluminium posts + top frame rails (z=240..1020)
    parts = [pedestal]
    post_h = 780
    for name, px, py in [
        ("post_fl", -885, -325),
        ("post_fr", 885, -325),
        ("post_rl", -885, 315),
        ("post_rr", 885, 315),
    ]:
        parts.append(
            s3d.at(s3d.material(s3d.box(name, 30, 30, post_h), *ALU), x=px, y=py, z=240)
        )

    top_front = s3d.at(s3d.material(s3d.box("top_rail_front", 1740, 30, 30), *ALU), x=0, y=-325, z=990)
    top_back = s3d.at(s3d.material(s3d.box("top_rail_back", 1740, 30, 30), *ALU), x=0, y=315, z=990)
    top_left = s3d.at(s3d.material(s3d.box("top_rail_left", 30, 610, 30), *ALU), x=-885, y=-5, z=990)
    top_right = s3d.at(s3d.material(s3d.box("top_rail_right", 30, 610, 30), *ALU), x=885, y=-5, z=990)
    parts.extend([top_front, top_back, top_left, top_right])

    # Clear glass front, end, and top panels
    glass_front = s3d.at(s3d.material(s3d.box("glass_front", 1740, 12, 750), *GLASS), x=0, y=-325, z=240)
    glass_left = s3d.at(s3d.material(s3d.box("glass_left", 12, 610, 750), *GLASS), x=-885, y=-5, z=240)
    glass_right = s3d.at(s3d.material(s3d.box("glass_right", 12, 610, 750), *GLASS), x=885, y=-5, z=240)
    glass_top = s3d.at(s3d.material(s3d.box("glass_top", 1740, 610, 12), *GLASS), x=0, y=-5, z=1004)
    parts.extend([glass_front, glass_left, glass_right, glass_top])

    # 3 glass shelves spanning full width to touch end glass panels
    for sz in [420, 610, 800]:
        shelf = s3d.at(s3d.material(s3d.box(f"glass_shelf_{sz}", 1766, 580, 12), *GLASS), x=0, y=-5, z=sz)
        parts.append(shelf)
        for i, (px, mat) in enumerate([(-550, PLUSH_RED), (-180, PLUSH_GOLD), (180, PLUSH_TEAL), (550, PLUSH_RED)]):
            prize = s3d.at(s3d.material(s3d.box(f"prize_{sz}_{i}", 110, 90, 110), *mat), x=px, y=-5, z=sz + 12)
            parts.append(prize)

    # Twin hinged framed glass doors on clerk side (+Y)
    door_l = s3d.at(s3d.material(s3d.box("prize_door_l_glass", 860, 14, 746), *GLASS), x=-435, y=315, z=242)
    door_l_handle = s3d.at(s3d.material(s3d.box("prize_door_l_handle", 16, 18, 90), *ALU), x=-30, y=330, z=580)
    door_l_grp = s3d.group("prize_door_l_group", door_l, door_l_handle)
    s3d.joint("prize_door_l", door_l_grp, on=s3d.bbox(parts[3], "-X+Y-Z"), kind="revolute", axis="-Z", range=(0, 105))

    door_r = s3d.at(s3d.material(s3d.box("prize_door_r_glass", 860, 14, 746), *GLASS), x=435, y=315, z=242)
    door_r_handle = s3d.at(s3d.material(s3d.box("prize_door_r_handle", 16, 18, 90), *ALU), x=30, y=330, z=580)
    door_r_grp = s3d.group("prize_door_r_group", door_r, door_r_handle)
    s3d.joint("prize_door_r", door_r_grp, on=s3d.bbox(parts[4], "+X+Y-Z"), kind="revolute", axis="Z", range=(0, 105))

    return s3d.assembly("arcade_ticket_counter_case", *parts, door_l_grp, door_r_grp)
