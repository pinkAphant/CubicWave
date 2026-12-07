"""Armored Brotherhood of Steel overpass checkpoint gantry (6000x1300x4500mm)."""
import sand3d as s3d

STEEL = ("painted_metal", "#485058")
SIGN = ("painted_metal", "#B43C28")
CONCRETE = ("concrete", "#787A74")
LIGHT = ("light", "#FF5238")
WHITE = ("painted_metal", "#E6E4DA")


def build():
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box("footing_l", 760, 1300, 380), *CONCRETE), x=-2620, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("footing_r", 760, 1300, 380), *CONCRETE), x=2620, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("tower_l", 320, 320, 4120), *STEEL), x=-2620, z=380))
    parts.append(s3d.at(s3d.material(s3d.box("tower_r", 320, 320, 4120), *STEEL), x=2620, z=380))
    parts.append(s3d.at(s3d.material(s3d.box("truss_bottom", 5520, 260, 200), *STEEL), z=3580))
    parts.append(s3d.at(s3d.material(s3d.box("truss_top", 5520, 260, 200), *STEEL), z=4280))
    parts.append(s3d.at(s3d.material(s3d.box("main_sign_board", 3240, 80, 1280), *SIGN), y=-170, z=3300))
    parts.append(s3d.at(s3d.material(s3d.box("sign_text_band", 2760, 20, 140), *WHITE), y=-216, z=3880))
    parts.append(s3d.at(s3d.material(s3d.box("sign_floodlight_l", 180, 100, 90), *LIGHT), x=-960, y=-260, z=4360))
    parts.append(s3d.at(s3d.material(s3d.box("sign_floodlight_r", 180, 100, 90), *LIGHT), x=960, y=-260, z=4360))
    return s3d.assembly("highway_gantry_brotherhood_barricade", *parts)
