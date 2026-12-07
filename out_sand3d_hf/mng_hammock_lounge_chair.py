"""Sculpted tropical teak lounge chair with A-frame sled runners, slatted cradle seat, mango cushions, and side lassi drink tray."""
import sand3d as s3d

W = 760
RUNNER_L = 1320
SEAT_Z = 340

TEAK = ("walnut", "#6E4222")
MANGO = ("fabric", "#F5A623")
CORAL = ("fabric", "#E5593F")
BRASS = ("brass", "#D8A84E")
GLASS = ("glass", "#FFE699")
LEAF = ("leaf", "#2E7D4F")


def build():
    parts = []
    # Sled runners + A-frame side legs seated at z = 0
    for tag, sx in (("l", -320), ("r", 320)):
        runner = s3d.at(
            s3d.material(s3d.box(f"sled_runner_{tag}", 54, RUNNER_L, 48), *TEAK),
            x=sx, z=0,
        )
        leg_f = s3d.at(
            s3d.material(s3d.box(f"front_leg_{tag}", 48, 80, SEAT_Z - 48), *TEAK),
            x=sx, y=-380, z=48,
        )
        leg_r = s3d.at(
            s3d.material(s3d.box(f"rear_leg_{tag}", 48, 80, SEAT_Z + 120), *TEAK),
            x=sx, y=380, z=48,
        )
        arm = s3d.at(
            s3d.material(s3d.box(f"armrest_rail_{tag}", 68, 720, 36), *TEAK),
            x=sx, y=-20, z=SEAT_Z + 180,
        )
        arm_post = s3d.at(
            s3d.material(s3d.box(f"front_arm_post_{tag}", 44, 60, 180), *TEAK),
            x=sx, y=-340, z=SEAT_Z,
        )
        parts.extend([runner, leg_f, leg_r, arm, arm_post])

    # Cross stretchers
    for i, sy in enumerate((-380, 380)):
        stretcher = s3d.at(
            s3d.material(s3d.box(f"cross_stretcher_{i}", 592, 48, 44), *TEAK),
            y=sy, z=110,
        )
        parts.append(stretcher)

    # Slatted seat deck & reclined backrest frame
    seat_frame = s3d.at(
        s3d.material(s3d.box("seat_platform_deck", 600, 760, 36), *TEAK),
        y=-40, z=SEAT_Z,
    )
    back_frame = s3d.at(
        s3d.material(s3d.box("backrest_panel", 600, 40, 560), *TEAK),
        y=340, z=SEAT_Z + 36, rx=22,
    )
    parts.extend([seat_frame, back_frame])

    # Plump mango seat cushion & coral headrest bolster
    seat_cushion = s3d.at(
        s3d.material(s3d.box("mango_seat_cushion", 580, 680, 90), *MANGO),
        y=-40, z=SEAT_Z + 36,
    )
    back_cushion = s3d.at(
        s3d.material(s3d.box("mango_back_cushion", 560, 80, 440), *MANGO),
        y=280, z=SEAT_Z + 90, rx=22,
    )
    parts.extend([seat_cushion, back_cushion])

    with s3d.facets(12):
        # Rest bolster directly against front face of tilted back_cushion
        bolster = s3d.at(
            s3d.material(s3d.cylinder("coral_headrest_bolster", 130, 520), *CORAL),
            x=-260, y=200, z=SEAT_Z + 370, ry=90,
        )
        # Side drink tray attached to right armrest
        drink_tray = s3d.at(
            s3d.material(s3d.cylinder("side_drink_tray", 210, 24), *TEAK),
            x=410, y=-180, z=SEAT_Z + 186,
        )
        # Garnished mango lassi tumbler on tray
        tumbler = s3d.at(
            s3d.material(s3d.cylinder("mango_lassi_tumbler", 84, 130), *GLASS),
            x=410, y=-180, z=SEAT_Z + 210,
        )
        straw = s3d.at(
            s3d.material(s3d.cylinder("brass_sip_straw", 12, 170), *BRASS),
            x=426, y=-180, z=SEAT_Z + 220,
        )
        garnish = s3d.at(
            s3d.material(s3d.box("mango_wedge_garnish", 36, 18, 36), *LEAF),
            x=378, y=-180, z=SEAT_Z + 324,
        )
        parts.extend([bolster, drink_tray, tumbler, straw, garnish])

    return s3d.assembly("mng_hammock_lounge_chair", *parts)
