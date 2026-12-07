"""Vice City neon-ringed pastel lounge speaker tower (460x420x1140mm)."""
import sand3d as s3d

CAB = ("painted_metal", "#2A2438")
TRIM = ("painted_metal", "#FF42A8")
NEON = ("light", "#22E8E8")
CONE = ("rubber", "#14161A")
STEEL = ("steel", "#2D323A")


def build():
    parts = []
    # Multi-driver vertical disco PA speaker cabinet
    parts.append(s3d.material(s3d.box("feet_1", 500, 420, 40), *STEEL))
    parts.append(s3d.at(s3d.material(s3d.box("cabinet_2", 540, 460, 1080), *CAB), z=40))
    parts.append(s3d.at(s3d.material(s3d.cylinder("woofer_3", 320, 26), *CONE), y=-228, z=320, rx=90))
    parts.append(s3d.at(s3d.material(s3d.torus("ring_4", 320, 20), *NEON), y=-236, z=320, rx=90))
    parts.append(s3d.at(s3d.material(s3d.cylinder("woofer_5", 320, 26), *CONE), y=-228, z=680, rx=90))
    parts.append(s3d.at(s3d.material(s3d.torus("ring_6", 320, 20), *NEON), y=-236, z=680, rx=90))
    parts.append(s3d.at(s3d.material(s3d.box("tweeter_bar_7", 420, 30, 140), *TRIM), y=-232, z=910))
    parts.append(s3d.at(s3d.material(s3d.box("neon_accent_8", 460, 24, 34), *NEON), y=-236, z=1070))
    return s3d.assembly("disco_speaker_neon_lounge", *parts)
