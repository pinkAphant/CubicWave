"""Weathered rusted-steel wasteland freeway sign gantry (6200x1180x4600mm)."""
import sand3d as s3d

STEEL = ("painted_metal", "#744A36")
SIGN = ("painted_metal", "#2B563C")
CONCRETE = ("concrete", "#787A74")
LIGHT = ("light", "#FFB442")
WHITE = ("painted_metal", "#E6E4DA")


def build():
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box("footing_l", 760, 1180, 380), *CONCRETE), x=-2720, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("footing_r", 760, 1180, 380), *CONCRETE), x=2720, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("tower_l", 320, 320, 4220), *STEEL), x=-2720, z=380))
    parts.append(s3d.at(s3d.material(s3d.box("tower_r", 320, 320, 4220), *STEEL), x=2720, z=380))
    parts.append(s3d.at(s3d.material(s3d.box("truss_bottom", 5720, 260, 200), *STEEL), z=3680))
    parts.append(s3d.at(s3d.material(s3d.box("truss_top", 5720, 260, 200), *STEEL), z=4380))
    parts.append(s3d.at(s3d.material(s3d.box("main_sign_board", 3348, 80, 1280), *SIGN), y=-170, z=3400))
    parts.append(s3d.at(s3d.material(s3d.box("sign_text_band", 2852, 20, 140), *WHITE), y=-216, z=3980))
    parts.append(s3d.at(s3d.material(s3d.box("sign_floodlight_l", 180, 100, 90), *LIGHT), x=-992, y=-260, z=4460))
    parts.append(s3d.at(s3d.material(s3d.box("sign_floodlight_r", 180, 100, 90), *LIGHT), x=992, y=-260, z=4460))
    return s3d.assembly("highway_gantry_rusted_span", *parts)
