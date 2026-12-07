"""22-inch acoustic bass kick drum with spurs and articulated beater pedal."""
import sand3d as s3d

SHELL_DIA = 560
SHELL_D = 460
HOOP_DIA = 580
HOOP_D = 32
HEAD_DIA = 552
CENTER_Z = 350
DRUM_Y = -48  # shell spans y=-278..+182

CRIMSON = ("glossy_plastic", "#B8292F")
BIRCH = ("birch", "#D7B482")
CREAM = ("plastic", "#F2ECE0")
CHROME = ("chrome", "#D5DAE0")
STEEL = ("steel", "#3A3F45")
RUBBER = ("rubber", "#23262A")
FELT = ("fabric", "#EAE4D8")


def build():
    parts = []
    with s3d.facets(16):
        # rx=90 maps local +Z (0..L) to -Y (0..-L), so y = Y0 + L//2 centers at Y0
        shell = s3d.at(
            s3d.material(s3d.cylinder("kick_shell", SHELL_DIA, SHELL_D), *CRIMSON),
            x=0,
            y=DRUM_Y + SHELL_D // 2,
            z=CENTER_Z,
            rx=90,
        )
        front_head = s3d.at(
            s3d.material(s3d.cylinder("resonant_front_head", HEAD_DIA, 12), *CREAM),
            x=0,
            y=DRUM_Y - SHELL_D // 2 + 2,
            z=CENTER_Z,
            rx=90,
        )
        rear_head = s3d.at(
            s3d.material(s3d.cylinder("batter_rear_head", HEAD_DIA, 12), *CREAM),
            x=0,
            y=DRUM_Y + SHELL_D // 2 + 10,
            z=CENTER_Z,
            rx=90,
        )
        front_hoop = s3d.at(
            s3d.material(s3d.cylinder("front_birch_hoop", HOOP_DIA, HOOP_D), *BIRCH),
            x=0,
            y=DRUM_Y - SHELL_D // 2 + 18,
            z=CENTER_Z,
            rx=90,
        )
        rear_hoop = s3d.at(
            s3d.material(s3d.cylinder("rear_birch_hoop", HOOP_DIA, HOOP_D), *BIRCH),
            x=0,
            y=DRUM_Y + SHELL_D // 2 + 16,
            z=CENTER_Z,
            rx=90,
        )
        parts.extend([shell, front_head, rear_head, front_hoop, rear_hoop])

    with s3d.facets(6):
        for side, sx in (("left", -1), ("right", 1)):
            spur_foot = s3d.at(
                s3d.material(s3d.cylinder(f"spur_foot_{side}", 24, 16), *RUBBER),
                x=sx * 308,
                y=-140,
                z=0,
            )
            s_bot = s3d.at(s3d.circle(14), x=sx * 308, y=-140, z=10)
            s_top = s3d.at(s3d.circle(14), x=sx * 215, y=-140, z=220)
            spur_rod = s3d.material(
                s3d.loft(f"spur_rod_{side}", s_bot, s_top), *STEEL
            )
            lug = s3d.at(
                s3d.material(s3d.box(f"tension_lug_{side}", 24, 60, 20), *CHROME),
                x=sx * 282,
                y=DRUM_Y,
                z=CENTER_Z,
            )
            parts.extend([spur_foot, spur_rod, lug])

    # Pedal clamp connects rear_hoop (y=+184, z=60) to pedal_base_plate (z=0..14)
    pedal_clamp = s3d.at(
        s3d.material(s3d.box("pedal_hoop_clamp", 60, 48, 76), *STEEL),
        x=0,
        y=170,
        z=10,
    )
    pedal_base = s3d.at(
        s3d.material(s3d.box("pedal_base_plate", 104, 136, 14), *STEEL),
        x=0,
        y=222,
        z=0,
    )
    pedal_post = s3d.at(
        s3d.material(s3d.box("pedal_upright_post", 64, 20, 110), *CHROME),
        x=0,
        y=235,
        z=14,
    )
    parts.extend([pedal_clamp, pedal_base, pedal_post])

    with s3d.facets(8):
        beater_shaft = s3d.at(
            s3d.material(s3d.cylinder("beater_shaft", 12, 230), *CHROME),
            x=0,
            y=245,
            z=100,
        )
        beater_ball = s3d.at(
            s3d.material(s3d.sphere("beater_felt_ball", 44), *FELT),
            x=0,
            y=238,
            z=310,
        )
    beater_group = s3d.group("beater_arm_group", beater_shaft, beater_ball)
    beater_joint = s3d.joint(
        "beater_hinge",
        beater_group,
        on=s3d.bbox(pedal_post, "+Y+Z"),
        kind="revolute",
        axis="X",
        range=(-35, 0),
    )

    return s3d.assembly("inst_drum_kick_22", *parts, beater_joint)
