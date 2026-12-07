"""Single-mast cantilever off-ramp directional sign gantry (4600x1000x4500mm)."""
import sand3d as s3d

STEEL = ("painted_metal", "#565E64")
SIGN = ("painted_metal", "#1E6B42")
CONCRETE = ("concrete", "#787A74")
LIGHT = ("light", "#FFE27A")
WHITE = ("painted_metal", "#E6E4DA")


def build():
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box("footing_mast", 900, 1000, 420), *CONCRETE), x=-1850, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("main_mast", 360, 360, 4080), *STEEL), x=-1850, z=420))
    parts.append(s3d.at(s3d.material(s3d.box("boom_lower", 4000, 220, 180), *STEEL), x=100, z=3540))
    parts.append(s3d.at(s3d.material(s3d.box("boom_upper", 4000, 220, 180), *STEEL), x=100, z=4180))
    parts.append(s3d.at(s3d.material(s3d.box("sign_panel", 2576, 80, 1180), *SIGN), x=480, y=-140, z=3320))
    parts.append(s3d.at(s3d.material(s3d.box("sign_border", 2392, 20, 120), *WHITE), x=480, y=-186, z=4180))
    parts.append(s3d.at(s3d.material(s3d.box("beacon_lamp", 180, 120, 140), *LIGHT), x=480, y=-240, z=4340))
    return s3d.assembly("highway_gantry_cantilever_offramp", *parts)
