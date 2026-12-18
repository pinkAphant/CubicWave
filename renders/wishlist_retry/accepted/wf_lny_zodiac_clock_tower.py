"""Festive plaza zodiac clock tower with stepped concrete base and illuminated dial."""
import sand3d as s3d

WIDTH = 760
DEPTH = 760
HEIGHT = 2450

CONCRETE = ("concrete", "#888A88")
RED_METAL = ("painted_metal", "#B82020")
DIAL_LIGHT = ("light", "#FFCF70")
DARK_STEEL = ("steel", "#2A2E34")


def build():
    parts = []
    # Stepped concrete base (760 x 760 x 260)
    step_1 = s3d.at(s3d.material(s3d.box("base_step_1", WIDTH, DEPTH, 140), *CONCRETE), z=0)
    step_2 = s3d.at(s3d.material(s3d.box("base_step_2", 620, 620, 120), *CONCRETE), z=140)
    parts.extend([step_1, step_2])

    # Red 4-sided tapered shaft (z=260..2040)
    shaft = s3d.at(
        s3d.material(s3d.box("clock_tower_shaft", 440, 440, 1780), *RED_METAL),
        z=260,
    )
    parts.append(shaft)

    # Projecting clock head housing (z=2040..2450)
    head = s3d.at(
        s3d.material(s3d.box("clock_head_housing", 620, 620, 410), *RED_METAL),
        z=2040,
    )
    parts.append(head)

    # Illuminated zodiac dial on front (-Y)
    dial = s3d.at(
        s3d.material(s3d.box("zodiac_dial_face", 340, 24, 340), *DIAL_LIGHT),
        y=-316,
        z=2075,
    )
    parts.append(dial)

    # Clock hands
    hand_h = s3d.at(s3d.material(s3d.box("clock_hand_hour", 24, 16, 90), *DARK_STEEL), y=-330, z=2245)
    hand_m = s3d.at(s3d.material(s3d.box("clock_hand_min", 110, 16, 22), *DARK_STEEL), x=40, y=-330, z=2234)
    parts.extend([hand_h, hand_m])

    return s3d.assembly("wf_lny_zodiac_clock_tower", *parts)
