"""760mm residential glass-top electric range stove with hinged oven door and drawer."""
import sand3d as s3d

STEEL = ("brushed_steel", "#B4BCC2")
GLASS = ("glass", "#181B1F")
BURNER = ("ceramic", "#5A2828")
DARK = ("painted_metal", "#23262A")
CHROME = ("chrome", "#DDE2E8")
RACK = ("steel", "#8C9298")

W = 760
D = 650
COOK_Z = 900
WALL_T = 40


def build():
    parts = []

    # Brushed steel housing (760 x 650 x 900) hollowed for oven & drawer cavities
    raw_body = s3d.at(
        s3d.material(s3d.box("stove_housing", W, D - 50, COOK_Z - 12), *STEEL),
        x=0,
        y=25,
        z=0,
    )
    oven_cut = s3d.at(
        s3d.box("oven_cavity_cut", 620, 520, 460),
        x=0,
        y=-50,
        z=350,
    )
    drawer_cut = s3d.at(
        s3d.box("drawer_cavity_cut", 620, 520, 180),
        x=0,
        y=-50,
        z=60,
    )
    housing = s3d.cut(raw_body, oven_cut, drawer_cut)
    parts.append(housing)

    # 2 oven racks inside cavity
    for rz in (480, 650):
        rack = s3d.at(
            s3d.material(s3d.box(f"oven_rack_{rz}", 600, 440, 12), *RACK),
            x=0,
            y=20,
            z=rz,
        )
        parts.append(rack)

    # Smooth black ceramic-glass cooktop at z=888..900
    cooktop = s3d.at(
        s3d.material(s3d.box("glass_cooktop", W, D, 16), *GLASS),
        x=0,
        y=0,
        z=COOK_Z - 16,
    )
    parts.append(cooktop)

    # 4 subtle red-tinted burner rings
    with s3d.facets(10):
        for i, (bx, by, bd) in enumerate(
            ((-190, -130, 210), (190, -130, 170), (-190, 110, 160), (190, 110, 210))
        ):
            ring = s3d.at(
                s3d.material(s3d.cylinder(f"burner_ring_{i}", bd, 10), *BURNER),
                x=bx,
                y=by,
                z=COOK_Z - 4,
            )
            parts.append(ring)

    # Sloped rear control panel (z = 900 .. 1140) with 5 dial knobs
    back_panel = s3d.at(
        s3d.material(s3d.box("control_backsplash", W, 110, 240), *STEEL),
        x=0,
        y=D // 2 - 55,
        z=COOK_Z,
    )
    control_face = s3d.at(
        s3d.material(s3d.box("control_face", W - 20, 20, 190), *DARK),
        x=0,
        y=D // 2 - 115,
        z=COOK_Z + 20,
        rx=12,
    )
    parts.extend([back_panel, control_face])

    with s3d.facets(8):
        for i, kx in enumerate((-260, -130, 0, 130, 260)):
            knob = s3d.at(
                s3d.material(s3d.cylinder(f"control_knob_{i}", 42, 26), *CHROME),
                x=kx,
                y=D // 2 - 115,
                z=COOK_Z + 120,
                rx=90,
            )
            parts.append(knob)

    # Windowed drop-down oven door on revolute joint `oven_door` (axis='-X', range=(0, 90))
    door_raw = s3d.at(
        s3d.material(s3d.box("oven_door_panel", 720, 36, 510), *STEEL),
        x=0,
        y=-D // 2 + 22,
        z=325,
    )
    win_cut = s3d.at(
        s3d.box("oven_window_cut", 480, 44, 290),
        x=0,
        y=-D // 2 + 22,
        z=435,
    )
    door_frame = s3d.cut(door_raw, win_cut)
    door_glass = s3d.at(
        s3d.material(s3d.box("oven_door_glass", 476, 12, 286), *GLASS),
        x=0,
        y=-D // 2 + 22,
        z=435,
    )
    door_handle = s3d.at(
        s3d.material(s3d.box("oven_door_handle", 580, 26, 22), *CHROME),
        x=0,
        y=-D // 2 + 13,
        z=790,
    )
    door_group = s3d.group("oven_door_group", door_frame, door_glass, door_handle)
    oven_joint = s3d.joint(
        "oven_door",
        door_group,
        on=s3d.bbox(housing, "-Y-Z"),
        kind="revolute",
        axis="-X",
        range=(0, 90),
    )

    # Lower pan storage drawer on prismatic joint `storage_drawer` (axis='-Y', range=(0, 380))
    drawer_front = s3d.at(
        s3d.material(s3d.box("drawer_front", 720, 36, 220), *STEEL),
        x=0,
        y=-D // 2 + 22,
        z=40,
    )
    drawer_tub = s3d.at(
        s3d.material(s3d.box("drawer_tub", 590, 420, 150), *DARK),
        x=0,
        y=-80,
        z=65,
    )
    drawer_handle = s3d.at(
        s3d.material(s3d.box("drawer_handle", 480, 22, 18), *CHROME),
        x=0,
        y=-D // 2 + 11,
        z=210,
    )
    drawer_group = s3d.group("storage_drawer_group", drawer_front, drawer_tub, drawer_handle)
    drawer_joint = s3d.joint(
        "storage_drawer",
        drawer_group,
        on=s3d.bbox(housing, "-Y-Z"),
        kind="prismatic",
        axis="-Y",
        range=(0, 380),
    )

    return s3d.assembly(
        "stove_electric_smooth_home",
        *parts,
        oven_joint,
        drawer_joint,
    )
