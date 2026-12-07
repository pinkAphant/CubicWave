"""Classic chattering wind-up teeth toy with hinged upper jaw (68x64x62mm)."""
import sand3d as s3d

WIDTH = 68
DEPTH = 64
HEIGHT = 62

GUM_PINK = ("plastic", "#E85C7A")
TOOTH_WHITE = ("ceramic", "#F4F2EC")
SHOE_RED = ("plastic", "#E84828")
KEY_BRASS = ("brass", "#D8A84E")
BODY_DARK = ("plastic", "#2A2E34")


def build():
    parts = []
    # Two sneaker feet seated at z=0 (spanning x=+-16, y=-4..+4, z=0..14)
    shoe_l = s3d.at(s3d.material(s3d.box("sneaker_foot_l", 18, 34, 14), *SHOE_RED), x=-16, y=-2, z=0)
    shoe_r = s3d.at(s3d.material(s3d.box("sneaker_foot_r", 18, 34, 14), *SHOE_RED), x=16, y=-2, z=0)
    parts.extend([shoe_l, shoe_r])

    # Lower wind-up gearbox housing & lower jaw gums (z=14..34)
    gearbox = s3d.at(s3d.material(s3d.box("windup_gearbox", 44, 36, 16), *BODY_DARK), y=6, z=14)
    lower_gum = s3d.at(s3d.material(s3d.box("lower_gum_arc", 64, 52, 14), *GUM_PINK), y=-4, z=20)
    parts.extend([gearbox, lower_gum])

    # Lower teeth row (z=34..42, 8mm tall)
    lower_teeth = s3d.at(s3d.material(s3d.box("lower_teeth_row", 56, 42, 8), *TOOTH_WHITE), y=-6, z=34)
    parts.append(lower_teeth)

    # Brass wind-up key on rear (+Y) face of gearbox
    with s3d.facets(8):
        key_stem = s3d.at(s3d.material(s3d.cylinder("wind_key_stem", 10, 14), *KEY_BRASS), y=30, z=18, rx=90)
        key_wing = s3d.at(s3d.material(s3d.box("wind_key_wing", 26, 8, 18), *KEY_BRASS), y=30, z=14)
    parts.extend([key_stem, key_wing])

    # Hinged upper jaw group (upper_teeth + upper_gum, z=42..62)
    upper_teeth = s3d.at(s3d.material(s3d.box("upper_teeth_row", 56, 42, 8), *TOOTH_WHITE), y=-6, z=42)
    upper_gum = s3d.at(s3d.material(s3d.box("upper_gum_arc", 68, 54, 12), *GUM_PINK), y=-4, z=50)
    upper_jaw_grp = s3d.group("upper_jaw_group", upper_teeth, upper_gum)
    s3d.joint("teeth_jaw_hinge", upper_jaw_grp, on=s3d.bbox(gearbox, "+Y+Z"), kind="revolute", axis="X", range=(0, 35))
    parts.append(upper_jaw_grp)

    return s3d.assembly("windup_chattering_teeth", *parts)
