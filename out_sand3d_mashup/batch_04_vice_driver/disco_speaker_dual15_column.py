"""Tall dual-15-inch 80s nightclub PA speaker column (520x460x1240mm)."""
import sand3d as s3d

CAB = ("painted_metal", "#1E2228")
TRIM = ("chrome", "#C8D0D8")
NEON = ("light", "#FF42A8")
CONE = ("rubber", "#14161A")
STEEL = ("steel", "#2D323A")


def build():
    parts = []
    # Multi-driver vertical disco PA speaker cabinet
    parts.append(s3d.material(s3d.box("feet_1", 500, 420, 40), *STEEL))
    parts.append(s3d.at(s3d.material(s3d.box("cabinet_2", 540, 460, 1200), *CAB), z=40))
    parts.append(s3d.at(s3d.material(s3d.cylinder("woofer_3", 320, 26), *CONE), y=-228, z=320, rx=90))
    parts.append(s3d.at(s3d.material(s3d.torus("ring_4", 320, 20), *TRIM), y=-236, z=320, rx=90))
    parts.append(s3d.at(s3d.material(s3d.cylinder("woofer_5", 320, 26), *CONE), y=-228, z=680, rx=90))
    parts.append(s3d.at(s3d.material(s3d.torus("ring_6", 320, 20), *TRIM), y=-236, z=680, rx=90))
    parts.append(s3d.at(s3d.material(s3d.box("tweeter_bar_7", 420, 30, 140), *TRIM), y=-232, z=1030))
    parts.append(s3d.at(s3d.material(s3d.box("neon_accent_8", 460, 24, 34), *NEON), y=-236, z=1190))
    return s3d.assembly("disco_speaker_dual15_column", *parts)
