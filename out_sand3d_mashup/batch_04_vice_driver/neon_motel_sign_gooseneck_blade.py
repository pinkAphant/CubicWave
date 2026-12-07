"""Cantilevered gooseneck art-deco motel vertical neon blade (1500x420x4400mm)."""
import sand3d as s3d

BODY = ("painted_metal", "#2B2D42")
NEON_A = ("light", "#00F5D4")
NEON_B = ("light", "#F15BB5")
NEON_C = ("light", "#FEE440")
CONCRETE = ("concrete", "#B0B5BA")
CHROME = ("chrome", "#D2D8DE")
STEEL = ("steel", "#2E333B")


def build():
    parts = []
    # Heavy concrete anchor base and vertical steel mast
    parts.append(s3d.at(s3d.material(s3d.box("anchor_1", 720, 420, 320), *CONCRETE), x=-420))
    parts.append(s3d.at(s3d.material(s3d.box("mast_2", 200, 200, 4080), *STEEL), x=-420, z=320))
    parts.append(s3d.at(s3d.material(s3d.box("arm_top_3", 1100, 140, 140), *CHROME), x=100, z=4160))
    parts.append(s3d.at(s3d.material(s3d.box("arm_mid_4", 960, 120, 110), *CHROME), x=40, z=1860))
    # Suspended vertical art-deco neon blade
    parts.append(s3d.at(s3d.material(s3d.box("blade_core_5", 520, 220, 2320), *BODY), x=360, z=1840))
    parts.append(s3d.at(s3d.material(s3d.box("neon_letter_6", 360, 244, 180), *NEON_A), x=360, z=2020))
    parts.append(s3d.at(s3d.material(s3d.box("neon_letter_7", 360, 244, 180), *NEON_A), x=360, z=2420))
    parts.append(s3d.at(s3d.material(s3d.box("neon_letter_8", 360, 244, 180), *NEON_A), x=360, z=2820))
    parts.append(s3d.at(s3d.material(s3d.box("neon_letter_9", 360, 244, 180), *NEON_A), x=360, z=3220))
    parts.append(s3d.at(s3d.material(s3d.box("neon_letter_10", 360, 244, 180), *NEON_A), x=360, z=3620))
    parts.append(s3d.at(s3d.material(s3d.box("side_fin_l_11", 60, 260, 2200), *NEON_B), x=90, z=1900))
    parts.append(s3d.at(s3d.material(s3d.box("side_fin_r_12", 60, 260, 2200), *NEON_B), x=630, z=1900))
    parts.append(s3d.at(s3d.material(s3d.box("crown_cap_13", 640, 260, 160), *NEON_C), x=360, z=4240))
    return s3d.assembly("neon_motel_sign_gooseneck_blade", *parts)
