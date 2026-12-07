"""Triple-module stacked nightclub line-array PA rig (680x520x1480mm)."""
import sand3d as s3d

CAB = ("painted_metal", "#20242C")
TRIM = ("painted_metal", "#6C757D")
NEON = ("light", "#00F5D4")
CONE = ("rubber", "#14161A")
STEEL = ("steel", "#2D323A")


def build():
    parts = []
    # Multi-driver vertical disco PA speaker cabinet
    parts.append(s3d.material(s3d.box("feet_1", 640, 420, 40), *STEEL))
    parts.append(s3d.at(s3d.material(s3d.box("cabinet_2", 680, 460, 1380), *CAB), z=40))
    parts.append(s3d.at(s3d.material(s3d.cylinder("woofer_3", 320, 26), *CONE), y=-228, z=320, rx=90))
    parts.append(s3d.at(s3d.material(s3d.torus("ring_4", 320, 20), *TRIM), y=-236, z=320, rx=90))
    parts.append(s3d.at(s3d.material(s3d.cylinder("woofer_5", 320, 26), *CONE), y=-228, z=680, rx=90))
    parts.append(s3d.at(s3d.material(s3d.torus("ring_6", 320, 20), *TRIM), y=-236, z=680, rx=90))
    parts.append(s3d.at(s3d.material(s3d.box("tweeter_bar_7", 560, 30, 140), *TRIM), y=-232, z=1210))
    parts.append(s3d.at(s3d.material(s3d.box("neon_accent_8", 600, 24, 34), *NEON), y=-236, z=1370))
    return s3d.assembly("disco_speaker_line_array", *parts)
