"""Extra-wide twin-sign interstate freeway split gantry (7400x1240x4900mm)."""
import sand3d as s3d

STEEL = ("painted_metal", "#586066")
SIGN = ("painted_metal", "#1C6640")
CONCRETE = ("concrete", "#787A74")
LIGHT = ("light", "#FFE89A")
WHITE = ("painted_metal", "#E6E4DA")


def build():
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box("footing_l", 760, 1240, 380), *CONCRETE), x=-3320, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("footing_r", 760, 1240, 380), *CONCRETE), x=3320, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("tower_l", 320, 320, 4520), *STEEL), x=-3320, z=380))
    parts.append(s3d.at(s3d.material(s3d.box("tower_r", 320, 320, 4520), *STEEL), x=3320, z=380))
    parts.append(s3d.at(s3d.material(s3d.box("truss_bottom", 6920, 260, 200), *STEEL), z=3980))
    parts.append(s3d.at(s3d.material(s3d.box("truss_top", 6920, 260, 200), *STEEL), z=4680))
    parts.append(s3d.at(s3d.material(s3d.box("sign_board_1", 2220, 80, 1260), *SIGN), x=-1480, y=-170, z=3720))
    parts.append(s3d.at(s3d.material(s3d.box("sign_lamp_1", 420, 90, 90), *LIGHT), x=-1480, y=-260, z=4760))
    parts.append(s3d.at(s3d.material(s3d.box("sign_board_2", 2220, 80, 1260), *SIGN), x=1480, y=-170, z=3720))
    parts.append(s3d.at(s3d.material(s3d.box("sign_lamp_2", 420, 90, 90), *LIGHT), x=1480, y=-260, z=4760))
    return s3d.assembly("highway_gantry_double_split", *parts)
