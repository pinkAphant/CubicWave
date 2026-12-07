"""Vault-Tec blue-and-yellow highway checkpoint gantry arch (5800x1100x4400mm)."""
import sand3d as s3d

STEEL = ("painted_metal", "#2C5282")
SIGN = ("painted_metal", "#D9B032")
CONCRETE = ("concrete", "#787A74")
LIGHT = ("light", "#4AE8FF")
WHITE = ("painted_metal", "#E6E4DA")


def build():
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box("footing_l", 760, 1100, 380), *CONCRETE), x=-2520, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("footing_r", 760, 1100, 380), *CONCRETE), x=2520, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("tower_l", 320, 320, 4020), *STEEL), x=-2520, z=380))
    parts.append(s3d.at(s3d.material(s3d.box("tower_r", 320, 320, 4020), *STEEL), x=2520, z=380))
    parts.append(s3d.at(s3d.material(s3d.box("truss_bottom", 5320, 260, 200), *STEEL), z=3480))
    parts.append(s3d.at(s3d.material(s3d.box("truss_top", 5320, 260, 200), *STEEL), z=4180))
    parts.append(s3d.at(s3d.material(s3d.box("main_sign_board", 3132, 80, 1280), *SIGN), y=-170, z=3200))
    parts.append(s3d.at(s3d.material(s3d.box("sign_text_band", 2668, 20, 140), *WHITE), y=-216, z=3780))
    parts.append(s3d.at(s3d.material(s3d.box("sign_floodlight_l", 180, 100, 90), *LIGHT), x=-928, y=-260, z=4260))
    parts.append(s3d.at(s3d.material(s3d.box("sign_floodlight_r", 180, 100, 90), *LIGHT), x=928, y=-260, z=4260))
    return s3d.assembly("highway_gantry_vault_checkpoint", *parts)
