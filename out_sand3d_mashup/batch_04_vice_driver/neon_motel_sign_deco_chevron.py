"""Stepped art-deco chevron neon motel pylon with coral fins (1900x540x4600mm)."""
import sand3d as s3d

BODY = ("painted_metal", "#F2A6A6")
NEON_A = ("light", "#FF3884")
NEON_B = ("light", "#38E8FF")
NEON_C = ("light", "#FFE45E")
CONCRETE = ("concrete", "#D9CFC1")
CHROME = ("chrome", "#D2D8DE")
STEEL = ("steel", "#2E333B")


def build():
    parts = []
    # Stepped art-deco monument plinth
    parts.append(s3d.material(s3d.box("plinth1_1", 1500, 540, 360), *CONCRETE))
    parts.append(s3d.at(s3d.material(s3d.box("plinth2_2", 1240, 460, 280), *CONCRETE), z=360))
    # Layered stepped pylon body with pastel fins
    parts.append(s3d.at(s3d.material(s3d.box("core_low_3", 1040, 340, 1900), *BODY), z=640))
    parts.append(s3d.at(s3d.material(s3d.box("core_mid_4", 840, 320, 1200), *BODY), z=2540))
    parts.append(s3d.at(s3d.material(s3d.box("core_top_5", 600, 280, 860), *BODY), z=3740))
    parts.append(s3d.at(s3d.material(s3d.box("fin_l_6", 140, 380, 180), *NEON_A), x=-560, z=2200, rz=15))
    parts.append(s3d.at(s3d.material(s3d.box("fin_r_7", 140, 380, 180), *NEON_A), x=560, z=2200, rz=-15))
    parts.append(s3d.at(s3d.material(s3d.box("fin_l_8", 140, 380, 180), *NEON_A), x=-470, z=2960, rz=15))
    parts.append(s3d.at(s3d.material(s3d.box("fin_r_9", 140, 380, 180), *NEON_A), x=470, z=2960, rz=-15))
    parts.append(s3d.at(s3d.material(s3d.box("fin_l_10", 140, 380, 180), *NEON_A), x=-380, z=3720, rz=15))
    parts.append(s3d.at(s3d.material(s3d.box("fin_r_11", 140, 380, 180), *NEON_A), x=380, z=3720, rz=-15))
    parts.append(s3d.at(s3d.material(s3d.box("neon_band_12", 740, 360, 75), *NEON_B), z=1050))
    parts.append(s3d.at(s3d.material(s3d.box("neon_band_13", 660, 360, 75), *NEON_B), z=1770))
    parts.append(s3d.at(s3d.material(s3d.box("neon_band_14", 580, 360, 75), *NEON_B), z=2490))
    parts.append(s3d.at(s3d.material(s3d.box("neon_band_15", 500, 360, 75), *NEON_B), z=3210))
    parts.append(s3d.at(s3d.material(s3d.cylinder("spire_16", 60, 420), *CHROME), z=4180))
    parts.append(s3d.at(s3d.material(s3d.sphere("beacon_17", 140), *NEON_C), z=4460))
    return s3d.assembly("neon_motel_sign_deco_chevron", *parts)
