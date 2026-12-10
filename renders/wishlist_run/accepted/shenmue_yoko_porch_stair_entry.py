"""Shenmue PS2-style covered front porch with timber steps and mailbox."""
import sand3d as s3d

PLASTER = ("concrete", "#E6DCC8")
HINOKI = ("walnut", "#4A3222")
ROOF_TILE = ("ceramic", "#363C46")
MAILBOX = ("painted_metal", "#3A5878")
POST = ("oak", "#6E4A2E")

WIDTH = 1400
DEPTH = 1100
HEIGHT = 2320


def build():
    parts = []
    # Two timber steps at z=0..240 (front -Y)
    step_1 = s3d.at(s3d.box("porch_step_lower", WIDTH, 320, 120), y=-390, z=0)
    step_2 = s3d.at(s3d.box("porch_step_upper", WIDTH, 320, 120), y=-190, z=120)
    parts.extend([s3d.material(step_1, *HINOKI), s3d.material(step_2, *HINOKI)])

    # Main plaster house block (z=240..2320)
    house = s3d.at(s3d.box("plaster_house_block", WIDTH, 780, 2080), y=160, z=240)
    parts.append(s3d.material(house, *PLASTER))

    # Dark hinoki porch deck & roof canopy
    porch_deck = s3d.at(s3d.box("porch_timber_deck", WIDTH, 320, 40), y=-160, z=240)
    canopy = s3d.at(s3d.box("porch_roof_canopy", WIDTH, 420, 90), y=-340, z=1960)
    parts.extend([s3d.material(porch_deck, *HINOKI), s3d.material(canopy, *ROOF_TILE)])

    # Twin porch columns + handrail
    for side, cx in [("left", -620), ("right", 620)]:
        col = s3d.at(s3d.box(f"porch_column_{side}", 90, 90, 1720), x=cx, y=-440, z=240)
        parts.append(s3d.material(col, *HINOKI))

    rail_post = s3d.at(s3d.box("porch_handrail_post", 70, 70, 760), x=-620, y=-440, z=280)
    rail_bar = s3d.at(s3d.box("porch_handrail_bar", 70, 340, 50), x=-620, y=-280, z=980)
    parts.extend([s3d.material(rail_post, *HINOKI), s3d.material(rail_bar, *HINOKI)])

    # Real mailbox on post beside porch
    mb_post = s3d.at(s3d.box("mailbox_post", 70, 70, 860), x=560, y=-460, z=0)
    mb_box = s3d.at(s3d.box("mailbox_box", 160, 260, 140), x=560, y=-460, z=860)
    parts.extend([s3d.material(mb_post, *POST), s3d.material(mb_box, *MAILBOX)])

    return s3d.assembly("shenmue_yoko_porch_stair_entry", *parts)
