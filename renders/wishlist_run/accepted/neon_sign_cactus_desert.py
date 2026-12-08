"""Southwest lounge glass neon cactus sign seated on steel base."""
import sand3d as s3d

STEEL = ("steel", "#2E3238")
GLASS = ("glass", "#D4EEF4")
GREEN = ("light", "#34E860")
ORANGE = ("light", "#FFAA2B")

WIDTH = 440
DEPTH = 65
HEIGHT = 580


def build():
    parts = []
    # Steel base plate seated at z=0
    base_plate = s3d.at(s3d.material(s3d.box("sign_base_plate", 220, DEPTH, 24), *STEEL), z=0)
    parts.append(base_plate)

    # Frosted glass backing panel (z=24..580)
    glass_panel = s3d.at(s3d.material(s3d.box("frosted_glass_panel", WIDTH, 14, HEIGHT - 24), *GLASS), y=12, z=24)
    parts.append(glass_panel)

    # Glowing orange pot (z=24..160)
    pot = s3d.at(s3d.material(s3d.box("neon_pot", 140, 18, 110), *ORANGE), y=-10, z=24)
    rim = s3d.at(s3d.material(s3d.box("neon_pot_rim", 170, 18, 26), *ORANGE), y=-10, z=134)
    parts.extend([pot, rim])

    # Glowing green saguaro trunk and arms (z=160..560)
    trunk = s3d.at(s3d.material(s3d.box("saguaro_trunk", 56, 18, 400), *GREEN), y=-10, z=160)
    arm_l = s3d.at(s3d.material(s3d.box("saguaro_arm_l", 110, 18, 44), *GREEN), x=-80, y=-10, z=320)
    arm_l_up = s3d.at(s3d.material(s3d.box("saguaro_arm_l_up", 44, 18, 140), *GREEN), x=-115, y=-10, z=320)
    arm_r = s3d.at(s3d.material(s3d.box("saguaro_arm_r", 110, 18, 44), *GREEN), x=80, y=-10, z=380)
    arm_r_up = s3d.at(s3d.material(s3d.box("saguaro_arm_r_up", 44, 18, 120), *GREEN), x=115, y=-10, z=380)
    parts.extend([trunk, arm_l, arm_l_up, arm_r, arm_r_up])

    return s3d.assembly("neon_sign_cactus_desert", *parts)
