"""Open miniature tin jack-in-the-box with hinged lid and jester head (105x105x195mm)."""
import sand3d as s3d

WIDTH = 86
DEPTH = 101
HEIGHT = 195
WALL_T = 10

TIN_RED = ("painted_metal", "#C93238")
TIN_GOLD = ("painted_metal", "#F0C432")
SPRING_STEEL = ("steel", "#B6BEC6")
JESTER_SKIN = ("plastic", "#F2DEC4")
CAP_BLUE = ("painted_metal", "#2E5896")


def build():
    parts = []
    # Hollowed tin box (105x105x105mm seated at z=0)
    outer_box = s3d.box("tin_box_outer", WIDTH, DEPTH, 105)
    cavity = s3d.at(s3d.box("tin_box_cavity", WIDTH - 2 * WALL_T, DEPTH - 2 * WALL_T, 105 - WALL_T), z=WALL_T)
    tin_box = s3d.at(s3d.material(s3d.cut(outer_box, cavity), *TIN_RED), z=0)
    parts.append(tin_box)

    # Gold trim band around box waist
    trim_band = s3d.at(s3d.material(s3d.box("tin_gold_band", WIDTH + 4, DEPTH + 4, 14), *TIN_GOLD), z=46)
    parts.append(trim_band)

    # Side crank handle on +X face
    with s3d.facets(8):
        crank_shaft = s3d.at(s3d.material(s3d.cylinder("crank_shaft", 10, 14), *SPRING_STEEL), x=WIDTH // 2, z=52, ry=90)
        crank_knob = s3d.at(s3d.material(s3d.box("crank_knob", 12, 12, 22), *TIN_GOLD), x=WIDTH // 2 + 12, z=52)
    parts.extend([crank_shaft, crank_knob])

    # Hinged tin lid on +Y+Z edge
    lid_plate = s3d.at(s3d.material(s3d.box("tin_lid_plate", WIDTH, DEPTH, 12), *TIN_GOLD), y=0, z=105)
    s3d.joint("jack_lid_hinge", lid_plate, on=s3d.bbox(tin_box, "+Y+Z"), kind="revolute", axis="X", range=(0, 110))
    parts.append(lid_plate)

    # Coiled steel neck spring & jester head rising to z=195mm
    with s3d.facets(8):
        spring_col = s3d.at(s3d.material(s3d.cylinder("neck_spring", 22, 36), *SPRING_STEEL), z=117)
        jester_head = s3d.at(s3d.material(s3d.sphere("jester_head", 38), *JESTER_SKIN), z=145)
        jester_cap = s3d.at(s3d.material(s3d.cone("jester_cap", 40, 22, d2=10), *CAP_BLUE), z=173)
    parts.extend([spring_col, jester_head, jester_cap])

    return s3d.assembly("jack_in_box_mini_tin", *parts)
