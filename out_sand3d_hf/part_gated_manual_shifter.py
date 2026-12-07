"""160x220x340 mm gated H-pattern manual gear shifter seated at z=0."""
import sand3d as s3d

WIDTH = 160
DEPTH = 220
HEIGHT = 340

ALU = ("aluminium", "#C8D0D6")
STEEL = ("steel", "#2E3238")
CHROME = ("chrome", "#CFD6DC")
KNOB_MAT = ("glossy_plastic", "#222428")


def build():
    parts = []
    # Lower steel mounting box seated at z=0
    base = s3d.at(s3d.material(s3d.chamfer(s3d.box("shifter_base_box", WIDTH, DEPTH, 90), 8), *STEEL), z=0)
    parts.append(base)

    # Four corner mounting bolts on the base flange
    with s3d.facets(10):
        for i, (sx, sy) in enumerate(((-1, -1), (1, -1), (-1, 1), (1, 1))):
            bolt = s3d.at(
                s3d.material(s3d.cylinder("base_bolt_%d" % i, 14, 12), *CHROME),
                x=sx * 64,
                y=sy * 94,
                z=90,
            )
            parts.append(bolt)

    # Slotted aluminium H-pattern gate plate
    gate_raw = s3d.at(s3d.box("h_gate_plate_raw", 124, 164, 16), z=90)
    slot_l = s3d.at(s3d.box("gate_slot_l", 16, 110, 24), x=-32, z=86)
    slot_c = s3d.at(s3d.box("gate_slot_c", 16, 110, 24), x=0, z=86)
    slot_r = s3d.at(s3d.box("gate_slot_r", 16, 110, 24), x=32, z=86)
    cross_slot = s3d.at(s3d.box("gate_cross_slot", 80, 16, 24), x=0, z=86)
    gate_plate = s3d.material(s3d.cut(gate_raw, slot_l, slot_c, slot_r, cross_slot), *ALU)
    parts.append(gate_plate)

    # Articulated shifter lever group: chrome shaft + collar + cue-ball knob
    with s3d.facets(12):
        shaft = s3d.at(s3d.material(s3d.cylinder("shifter_shaft", 18, 184), *CHROME), z=106)
        collar = s3d.at(s3d.material(s3d.cone("shift_knob_collar", 24, 18, 32), *ALU), z=280)
        knob = s3d.at(s3d.material(s3d.sphere("cue_ball_knob", 52), *KNOB_MAT), z=288)
    lever_grp = s3d.group("shifter_lever_group", shaft, collar, knob)
    s3d.joint(
        "shifter_tilt",
        lever_grp,
        on=s3d.bbox(base, "+Z"),
        kind="revolute",
        axis="X",
        range=(-18, 18),
    )
    parts.append(lever_grp)

    return s3d.assembly("part_gated_manual_shifter", *parts)
