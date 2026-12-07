"""Salvaged wasteland settlement welded-frame welcome arch (5400x1080x4300mm)."""
import sand3d as s3d

STEEL = ("painted_metal", "#6E4C38")
SIGN = ("painted_metal", "#A83228")
CONCRETE = ("concrete", "#787A74")
LIGHT = ("light", "#FFCC42")
WHITE = ("painted_metal", "#E6E4DA")


def build():
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box("footing_l", 760, 1080, 380), *CONCRETE), x=-2320, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("footing_r", 760, 1080, 380), *CONCRETE), x=2320, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("tower_l", 320, 320, 3920), *STEEL), x=-2320, z=380))
    parts.append(s3d.at(s3d.material(s3d.box("tower_r", 320, 320, 3920), *STEEL), x=2320, z=380))
    parts.append(s3d.at(s3d.material(s3d.box("truss_bottom", 4920, 260, 200), *STEEL), z=3380))
    parts.append(s3d.at(s3d.material(s3d.box("truss_top", 4920, 260, 200), *STEEL), z=4080))
    parts.append(s3d.at(s3d.material(s3d.box("main_sign_board", 2916, 80, 1280), *SIGN), y=-170, z=3100))
    parts.append(s3d.at(s3d.material(s3d.box("sign_text_band", 2484, 20, 140), *WHITE), y=-216, z=3680))
    parts.append(s3d.at(s3d.material(s3d.box("sign_floodlight_l", 180, 100, 90), *LIGHT), x=-864, y=-260, z=4160))
    parts.append(s3d.at(s3d.material(s3d.box("sign_floodlight_r", 180, 100, 90), *LIGHT), x=864, y=-260, z=4160))
    return s3d.assembly("highway_gantry_salvaged_billboard", *parts)
