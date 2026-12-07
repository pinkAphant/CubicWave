"""Classic twin-truss green interstate overpass sign gantry (6400x1200x4800mm)."""
import sand3d as s3d

STEEL = ("painted_metal", "#5C6468")
SIGN = ("painted_metal", "#1E6B42")
CONCRETE = ("concrete", "#787A74")
LIGHT = ("light", "#FFE48A")
WHITE = ("painted_metal", "#E6E4DA")


def build():
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box("footing_l", 760, 1200, 380), *CONCRETE), x=-2820, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("footing_r", 760, 1200, 380), *CONCRETE), x=2820, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("tower_l", 320, 320, 4420), *STEEL), x=-2820, z=380))
    parts.append(s3d.at(s3d.material(s3d.box("tower_r", 320, 320, 4420), *STEEL), x=2820, z=380))
    parts.append(s3d.at(s3d.material(s3d.box("truss_bottom", 5920, 260, 200), *STEEL), z=3880))
    parts.append(s3d.at(s3d.material(s3d.box("truss_top", 5920, 260, 200), *STEEL), z=4580))
    parts.append(s3d.at(s3d.material(s3d.box("main_sign_board", 3456, 80, 1280), *SIGN), y=-170, z=3600))
    parts.append(s3d.at(s3d.material(s3d.box("sign_text_band", 2944, 20, 140), *WHITE), y=-216, z=4180))
    parts.append(s3d.at(s3d.material(s3d.box("sign_floodlight_l", 180, 100, 90), *LIGHT), x=-1024, y=-260, z=4660))
    parts.append(s3d.at(s3d.material(s3d.box("sign_floodlight_r", 180, 100, 90), *LIGHT), x=1024, y=-260, z=4660))
    return s3d.assembly("highway_gantry_interstate_truss", *parts)
