"""Rolling red H-base engine assembly stand holding a low-poly V8 engine block."""
import sand3d as s3d

CRIMSON = ("painted_metal", "#C42824")
STEEL = ("steel", "#32363C")
ORANGE = ("painted_metal", "#D85622")
CHROME = ("chrome", "#DCE2E8")
ALU = ("aluminium", "#C4CCD4")


def build():
    parts = []
    with s3d.facets(10):
        for name, cx, cy in [
            ("caster_fl", -395, -465),
            ("caster_fr", 395, -465),
            ("caster_bl", -395, 465),
            ("caster_br", 395, 465),
        ]:
            parts.append(s3d.at(s3d.material(s3d.cylinder(name, 90, 96), *STEEL), x=cx, y=cy, z=0))

    leg_l = s3d.at(s3d.material(s3d.box("h_frame_l", 80, 1020, 80), *CRIMSON), x=-400, z=90)
    leg_r = s3d.at(s3d.material(s3d.box("h_frame_r", 80, 1020, 80), *CRIMSON), x=400, z=90)
    cross = s3d.at(s3d.material(s3d.box("h_frame_cross", 720, 100, 80), *CRIMSON), y=240, z=90)
    mast = s3d.at(s3d.material(s3d.box("support_mast", 100, 100, 750), *CRIMSON), y=240, z=170)
    mount_neck = s3d.at(s3d.material(s3d.box("mounting_head_neck", 90, 220, 90), *STEEL), y=120, z=810)
    mount_plate = s3d.at(s3d.material(s3d.box("mounting_4arm_plate", 240, 32, 220), *STEEL), y=0, z=750)
    parts.extend([leg_l, leg_r, cross, mast, mount_neck, mount_plate])

    crankcase = s3d.at(s3d.material(s3d.box("v8_crankcase", 240, 440, 220), *ORANGE), y=-220, z=700)
    bank_l = s3d.at(s3d.material(s3d.box("v8_bank_l", 140, 420, 150), *ORANGE), x=-120, y=-220, z=840, ry=-45)
    bank_r = s3d.at(s3d.material(s3d.box("v8_bank_r", 140, 420, 150), *ORANGE), x=120, y=-220, z=840, ry=45)
    valve_l = s3d.at(s3d.material(s3d.box("chrome_valve_cover_l", 100, 400, 44), *CHROME), x=-185, y=-220, z=940, ry=-45)
    valve_r = s3d.at(s3d.material(s3d.box("chrome_valve_cover_r", 100, 400, 44), *CHROME), x=185, y=-220, z=940, ry=45)
    intake = s3d.at(s3d.material(s3d.box("alu_intake_manifold", 160, 340, 210), *ALU), y=-220, z=900)
    parts.extend([crankcase, bank_l, bank_r, valve_l, valve_r, intake])

    with s3d.facets(12):
        air_cleaner = s3d.at(s3d.material(s3d.cylinder("air_cleaner_disc", 260, 80), *CHROME), y=-220, z=1100)
        pulley_1 = s3d.at(s3d.material(s3d.cylinder("crank_pulley", 110, 40), *STEEL), y=-440, z=780, rx=90)
        pulley_2 = s3d.at(s3d.material(s3d.cylinder("water_pump_pulley", 84, 40), *STEEL), y=-440, z=890, rx=90)
        parts.extend([air_cleaner, pulley_1, pulley_2])

    header_l = s3d.at(s3d.material(s3d.box("exhaust_header_l", 60, 360, 50), *STEEL), x=-220, y=-220, z=800)
    header_r = s3d.at(s3d.material(s3d.box("exhaust_header_r", 60, 360, 50), *STEEL), x=220, y=-220, z=800)
    parts.extend([header_l, header_r])

    return s3d.assembly("garage_engine_stand_v8", *parts)
