"""New Vegas neon-lit retro highway welcome gantry arch (6200x1160x4800mm)."""
import sand3d as s3d

STEEL = ("painted_metal", "#462A56")
SIGN = ("painted_metal", "#D4388C")
CONCRETE = ("concrete", "#787A74")
LIGHT = ("light", "#FFE45E")
WHITE = ("painted_metal", "#E6E4DA")


def build():
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box("footing_l", 760, 1160, 380), *CONCRETE), x=-2720, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("footing_r", 760, 1160, 380), *CONCRETE), x=2720, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("tower_l", 320, 320, 4420), *STEEL), x=-2720, z=380))
    parts.append(s3d.at(s3d.material(s3d.box("tower_r", 320, 320, 4420), *STEEL), x=2720, z=380))
    parts.append(s3d.at(s3d.material(s3d.box("truss_bottom", 5720, 260, 200), *STEEL), z=3880))
    parts.append(s3d.at(s3d.material(s3d.box("truss_top", 5720, 260, 200), *STEEL), z=4580))
    parts.append(s3d.at(s3d.material(s3d.box("sign_board_1", 1860, 80, 1260), *SIGN), x=-1240, y=-170, z=3620))
    parts.append(s3d.at(s3d.material(s3d.box("sign_lamp_1", 420, 90, 90), *LIGHT), x=-1240, y=-260, z=4660))
    parts.append(s3d.at(s3d.material(s3d.box("sign_board_2", 1860, 80, 1260), *SIGN), x=1240, y=-170, z=3620))
    parts.append(s3d.at(s3d.material(s3d.box("sign_lamp_2", 420, 90, 90), *LIGHT), x=1240, y=-260, z=4660))
    return s3d.assembly("highway_gantry_vegas_strip", *parts)
