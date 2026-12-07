"""C12 3m industrial warehouse woven-bar tool-crib security partition wall with gate."""
import sand3d as s3d

CHARCOAL = ("painted_metal", "#32363C")
STEEL = ("brushed_steel", "#A4ACB4")
BRASS = ("brass", "#D8A84E")


def build():
    parts = []
    # 4 heavy angle-iron frame posts (60x160x2600 at z=0)
    for name, px in [("post_outer_l", -1470), ("post_gate_l", -530), ("post_gate_r", 530), ("post_outer_r", 1470)]:
        parts.append(s3d.at(s3d.material(s3d.box(name, 60, 160, 2600), *CHARCOAL), x=px, y=0, z=0))

    # Top header rail + doorway lintel + wing bottom rails
    parts.append(s3d.at(s3d.material(s3d.box("top_header_rail", 2880, 160, 60), *CHARCOAL), x=0, y=0, z=2540))
    parts.append(s3d.at(s3d.material(s3d.box("doorway_lintel", 1000, 160, 60), *CHARCOAL), x=0, y=0, z=2150))
    parts.append(s3d.at(s3d.material(s3d.box("wing_bot_l", 880, 160, 60), *CHARCOAL), x=-1000, y=0, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("wing_bot_r", 880, 160, 60), *CHARCOAL), x=1000, y=0, z=0))

    # Security mesh bars (14mm) on left & right wings and transom
    for side, wx in [("l", -1000), ("r", 1000)]:
        for i, bx in enumerate([-330, -165, 0, 165, 330]):
            parts.append(s3d.at(s3d.material(s3d.box(f"vbar_{side}_{i}", 14, 14, 2480), *CHARCOAL), x=wx + bx, y=0, z=60))
        for j, bz in enumerate([520, 1040, 1560, 2080]):
            parts.append(s3d.at(s3d.material(s3d.box(f"hbar_{side}_{j}", 880, 14, 14), *CHARCOAL), x=wx, y=-16, z=bz))

    for i, bx in enumerate([-300, -100, 100, 300]):
        parts.append(s3d.at(s3d.material(s3d.box(f"transom_vbar_{i}", 14, 14, 330), *CHARCOAL), x=bx, y=0, z=2210))

    # Matching barred steel personnel door (990x40x2140) with padlock hasp
    g_frame_l = s3d.at(s3d.material(s3d.box("gate_stile_l", 40, 40, 2140), *CHARCOAL), x=-475, y=-20, z=10)
    g_frame_r = s3d.at(s3d.material(s3d.box("gate_stile_r", 40, 40, 2140), *CHARCOAL), x=475, y=-20, z=10)
    g_rail_b = s3d.at(s3d.material(s3d.box("gate_rail_b", 910, 40, 40), *CHARCOAL), x=0, y=-20, z=10)
    g_rail_t = s3d.at(s3d.material(s3d.box("gate_rail_t", 910, 40, 40), *CHARCOAL), x=0, y=-20, z=2110)
    g_bars = [
        s3d.at(s3d.material(s3d.box(f"gate_vbar_{i}", 14, 14, 2060), *CHARCOAL), x=bx, y=-20, z=50)
        for i, bx in enumerate([-270, -90, 90, 270])
    ] + [
        s3d.at(s3d.material(s3d.box(f"gate_hbar_{j}", 910, 14, 14), *CHARCOAL), x=0, y=-34, z=bz)
        for j, bz in enumerate([540, 1060, 1580])
    ]
    hasp = s3d.at(s3d.material(s3d.box("padlock_hasp", 44, 24, 64), *BRASS), x=440, y=-44, z=1040)

    gate_grp = s3d.group("cage_gate_group", g_frame_l, g_frame_r, g_rail_b, g_rail_t, *g_bars, hasp)
    s3d.joint(
        "cage_gate_hinge",
        gate_grp,
        on=s3d.bbox(parts[1], "+X-Y-Z"),
        kind="revolute",
        axis="-Z",
        range=(0, 115),
    )

    return s3d.assembly("ind_security_tool_cage_3m", *parts, gate_grp)
