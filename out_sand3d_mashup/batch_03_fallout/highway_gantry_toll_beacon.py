"""Solar-beacon wasteland highway toll-gate barrier gantry (5600x1100x4200mm)."""
import sand3d as s3d

STEEL = ("painted_metal", "#64686A")
SIGN = ("painted_metal", "#C89A2C")
CONCRETE = ("concrete", "#787A74")
LIGHT = ("light", "#FF9A28")
WHITE = ("painted_metal", "#E6E4DA")


def build():
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box("footing_l", 760, 1100, 380), *CONCRETE), x=-2420, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("footing_r", 760, 1100, 380), *CONCRETE), x=2420, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("tower_l", 320, 320, 3820), *STEEL), x=-2420, z=380))
    parts.append(s3d.at(s3d.material(s3d.box("tower_r", 320, 320, 3820), *STEEL), x=2420, z=380))
    parts.append(s3d.at(s3d.material(s3d.box("truss_bottom", 5120, 260, 200), *STEEL), z=3280))
    parts.append(s3d.at(s3d.material(s3d.box("truss_top", 5120, 260, 200), *STEEL), z=3980))
    parts.append(s3d.at(s3d.material(s3d.box("main_sign_board", 3024, 80, 1280), *SIGN), y=-170, z=3000))
    parts.append(s3d.at(s3d.material(s3d.box("sign_text_band", 2576, 20, 140), *WHITE), y=-216, z=3580))
    parts.append(s3d.at(s3d.material(s3d.box("sign_floodlight_l", 180, 100, 90), *LIGHT), x=-896, y=-260, z=4060))
    parts.append(s3d.at(s3d.material(s3d.box("sign_floodlight_r", 180, 100, 90), *LIGHT), x=896, y=-260, z=4060))
    return s3d.assembly("highway_gantry_toll_beacon", *parts)
