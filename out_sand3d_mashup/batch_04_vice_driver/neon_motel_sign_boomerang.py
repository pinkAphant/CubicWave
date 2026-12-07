"""Angled 80s highway boomerang motel sign with swept neon tubes (2200x480x4100mm)."""
import sand3d as s3d

BODY = ("painted_metal", "#1F4E5F")
NEON_A = ("light", "#FF4D6D")
NEON_B = ("light", "#00E5FF")
NEON_C = ("light", "#FFBE0B")
CONCRETE = ("concrete", "#949BA3")
CHROME = ("chrome", "#D2D8DE")
STEEL = ("steel", "#2E333B")


def build():
    parts = []
    # Slanted steel pylon and concrete curb footing
    parts.append(s3d.at(s3d.material(s3d.box("curb_1", 900, 480, 280), *CONCRETE), x=-200))
    parts.append(s3d.at(s3d.material(s3d.box("slant_pole_2", 180, 180, 3820), *STEEL), x=-180, z=280, ry=-8))
    # Swept boomerang sign wings and neon tubing
    parts.append(s3d.at(s3d.material(s3d.box("upper_wing_3", 1960, 260, 720), *BODY), x=120, z=2960, ry=10))
    parts.append(s3d.at(s3d.material(s3d.box("lower_wing_4", 1640, 240, 620), *BODY), x=40, z=1980, ry=-8))
    parts.append(s3d.at(s3d.material(s3d.box("neon_upper_5", 1780, 280, 140), *NEON_A), x=120, z=3240, ry=10))
    parts.append(s3d.at(s3d.material(s3d.box("neon_mid_6", 1480, 280, 140), *NEON_B), x=40, z=2220, ry=-8))
    parts.append(s3d.at(s3d.material(s3d.box("neon_vac_7", 840, 240, 220), *NEON_C), x=160, z=1420))
    return s3d.assembly("neon_motel_sign_boomerang", *parts)
