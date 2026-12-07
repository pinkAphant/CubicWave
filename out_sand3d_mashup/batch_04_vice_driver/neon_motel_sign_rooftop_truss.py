"""Rooftop steel-truss motel neon billboard frame with twin spotlights (3200x760x2800mm)."""
import sand3d as s3d

BODY = ("painted_metal", "#363A42")
NEON_A = ("light", "#FF3E6C")
NEON_B = ("light", "#42F5B3")
NEON_C = ("light", "#FFD166")
CONCRETE = ("concrete", "#7A8088")
CHROME = ("chrome", "#D2D8DE")
STEEL = ("steel", "#2E333B")


def build():
    parts = []
    # Rooftop angle-iron A-frame truss legs
    parts.append(s3d.at(s3d.material(s3d.box("base_pad_1", 240, 760, 80), *STEEL), x=-1300))
    parts.append(s3d.at(s3d.material(s3d.box("front_leg_2", 90, 90, 2620), *STEEL), x=-1300, y=-240, z=80))
    parts.append(s3d.at(s3d.material(s3d.box("back_brace_3", 80, 80, 2680), *STEEL), x=-1300, y=80, z=80, rx=14))
    parts.append(s3d.material(s3d.box("base_pad_4", 240, 760, 80), *STEEL))
    parts.append(s3d.at(s3d.material(s3d.box("front_leg_5", 90, 90, 2620), *STEEL), y=-240, z=80))
    parts.append(s3d.at(s3d.material(s3d.box("back_brace_6", 80, 80, 2680), *STEEL), y=80, z=80, rx=14))
    parts.append(s3d.at(s3d.material(s3d.box("base_pad_7", 240, 760, 80), *STEEL), x=1300))
    parts.append(s3d.at(s3d.material(s3d.box("front_leg_8", 90, 90, 2620), *STEEL), x=1300, y=-240, z=80))
    parts.append(s3d.at(s3d.material(s3d.box("back_brace_9", 80, 80, 2680), *STEEL), x=1300, y=80, z=80, rx=14))
    # Wide billboard neon frame and catwalk
    parts.append(s3d.at(s3d.material(s3d.box("catwalk_10", 3160, 340, 60), *STEEL), y=-320, z=920))
    parts.append(s3d.at(s3d.material(s3d.box("sign_frame_11", 3100, 180, 1520), *BODY), y=-220, z=1180))
    parts.append(s3d.at(s3d.material(s3d.box("neon_top_12", 2960, 210, 80), *NEON_A), y=-220, z=2600))
    parts.append(s3d.at(s3d.material(s3d.box("neon_bot_13", 2960, 210, 80), *NEON_A), y=-220, z=1200))
    parts.append(s3d.at(s3d.material(s3d.box("neon_block_14", 580, 210, 760), *NEON_B), x=-1020, y=-220, z=1560))
    parts.append(s3d.at(s3d.material(s3d.box("neon_block_15", 580, 210, 760), *NEON_B), x=-340, y=-220, z=1560))
    parts.append(s3d.at(s3d.material(s3d.box("neon_block_16", 580, 210, 760), *NEON_B), x=340, y=-220, z=1560))
    parts.append(s3d.at(s3d.material(s3d.box("neon_block_17", 580, 210, 760), *NEON_B), x=1020, y=-220, z=1560))
    parts.append(s3d.at(s3d.material(s3d.cylinder("spot_lamp_18", 140, 180), *NEON_C), x=-900, y=-440, z=980, rx=-35))
    parts.append(s3d.at(s3d.material(s3d.cylinder("spot_lamp_19", 140, 180), *NEON_C), x=900, y=-440, z=980, rx=-35))
    return s3d.assembly("neon_motel_sign_rooftop_truss", *parts)
