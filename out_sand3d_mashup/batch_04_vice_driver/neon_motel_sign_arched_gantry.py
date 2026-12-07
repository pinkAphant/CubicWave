"""Drive-in arched motel vacancy gantry spanning entry lane (3600x600x3600mm)."""
import sand3d as s3d

BODY = ("painted_metal", "#2C303A")
NEON_A = ("light", "#FF3B7A")
NEON_B = ("light", "#2AE8C8")
NEON_C = ("light", "#FFB703")
CONCRETE = ("concrete", "#888E96")
CHROME = ("chrome", "#D2D8DE")
STEEL = ("steel", "#2E333B")


def build():
    parts = []
    # Twin entry-lane gantry columns and overhead neon arch
    parts.append(s3d.at(s3d.material(s3d.box("pier_base_1", 460, 600, 300), *CONCRETE), x=-1620))
    parts.append(s3d.at(s3d.material(s3d.box("pier_col_2", 260, 320, 2500), *BODY), x=-1620, z=300))
    parts.append(s3d.at(s3d.material(s3d.box("pier_stripe_3", 280, 340, 160), *NEON_B), x=-1620, z=1800))
    parts.append(s3d.at(s3d.material(s3d.box("pier_base_4", 460, 600, 300), *CONCRETE), x=1620))
    parts.append(s3d.at(s3d.material(s3d.box("pier_col_5", 260, 320, 2500), *BODY), x=1620, z=300))
    parts.append(s3d.at(s3d.material(s3d.box("pier_stripe_6", 280, 340, 160), *NEON_B), x=1620, z=1800))
    parts.append(s3d.at(s3d.material(s3d.box("bridge_beam_7", 3560, 360, 620), *BODY), z=2800))
    parts.append(s3d.at(s3d.material(s3d.box("bridge_neon_a_8", 3280, 380, 240), *NEON_A), z=2990))
    parts.append(s3d.at(s3d.material(s3d.box("crown_arch_9", 2200, 320, 220), *NEON_C), z=3420))
    parts.append(s3d.at(s3d.material(s3d.sphere("bulb_10", 130), *NEON_B), x=-1100, y=-190, z=3560))
    parts.append(s3d.at(s3d.material(s3d.sphere("bulb_11", 130), *NEON_B), y=-190, z=3560))
    parts.append(s3d.at(s3d.material(s3d.sphere("bulb_12", 130), *NEON_B), x=1100, y=-190, z=3560))
    return s3d.assembly("neon_motel_sign_arched_gantry", *parts)
