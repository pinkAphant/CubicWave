"""Floor-standing industrial cast-steel pillar drill press with hinged belt guard lid."""
import math
import sand3d as s3d

GREY = ("painted_metal", "#5A626A")
STEEL = ("brushed_steel", "#B8C0C8")
CHROME = ("chrome", "#DCE2E8")


def build():
    base = s3d.at(s3d.material(s3d.box("cast_base_plate", 420, 680, 60), *GREY), y=0, z=0)
    parts = [base]

    with s3d.facets(12):
        pillar = s3d.at(s3d.material(s3d.cylinder("pillar_column", 84, 1450), *STEEL), y=220, z=60)
        collar = s3d.at(s3d.material(s3d.cylinder("table_collar", 124, 90), *GREY), y=220, z=840)
        parts.extend([pillar, collar])

    table_arm = s3d.at(s3d.material(s3d.box("table_arm", 100, 240, 60), *GREY), y=100, z=850)
    worktable = s3d.at(s3d.material(s3d.box("slotted_worktable", 340, 340, 44), *GREY), y=-60, z=880)
    crank = s3d.at(s3d.material(s3d.box("table_crank", 70, 24, 24), *CHROME), x=90, y=220, z=860)
    parts.extend([table_arm, worktable, crank])

    head = s3d.at(s3d.material(s3d.box("spindle_head_casting", 260, 560, 260), *GREY), y=40, z=1240)
    parts.append(head)

    with s3d.facets(10):
        motor = s3d.at(s3d.material(s3d.cylinder("rear_drive_motor", 180, 220), *GREY), y=240, z=1260)
        chuck = s3d.at(s3d.material(s3d.cone("drill_chuck", 56, 90, d2=32), *STEEL), y=-120, z=1150)
        bit = s3d.at(s3d.material(s3d.cylinder("drill_bit", 14, 110), *CHROME), y=-120, z=1040)
        hub = s3d.at(s3d.material(s3d.cylinder("quill_hub", 44, 40), *CHROME), x=124, y=-60, z=1370, ry=90)
        parts.extend([motor, chuck, bit, hub])

    for i in range(3):
        deg = i * 120
        rad = math.radians(deg)
        hy = -60 + round(70 * math.cos(rad))
        hz = 1370 + round(70 * math.sin(rad))
        parts.append(
            s3d.at(s3d.material(s3d.box(f"quill_spoke_{i}", 16, 130, 16), *CHROME), x=150, y=hy, z=hz, rx=deg)
        )

    belt_bot = s3d.at(s3d.material(s3d.box("belt_housing_bot", 280, 620, 20), *GREY), y=20, z=1500)
    belt_f = s3d.at(s3d.material(s3d.box("belt_housing_f", 280, 20, 90), *GREY), y=-280, z=1520)
    belt_b = s3d.at(s3d.material(s3d.box("belt_housing_b", 280, 20, 90), *GREY), y=320, z=1520)
    belt_l = s3d.at(s3d.material(s3d.box("belt_housing_l", 20, 580, 90), *GREY), x=-130, y=20, z=1520)
    belt_r = s3d.at(s3d.material(s3d.box("belt_housing_r", 20, 580, 90), *GREY), x=130, y=20, z=1520)
    parts.extend([belt_bot, belt_f, belt_b, belt_l, belt_r])

    lid = s3d.at(s3d.material(s3d.box("belt_guard_lid_panel", 280, 620, 30), *GREY), y=20, z=1610)
    s3d.joint("belt_guard_lid", lid, on=s3d.bbox(belt_b, "+Y+Z"), kind="revolute", axis="X", range=(0, 95))

    return s3d.assembly("garage_drill_press", *parts, lid)
