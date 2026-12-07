"""Tripod-mounted 80s mobile-DJ PA speaker cabinet (740x740x1680mm)."""
import sand3d as s3d

CAB = ("painted_metal", "#23272F")
TRIM = ("painted_metal", "#ADB5BD")
NEON = ("light", "#FF3E6C")
CONE = ("rubber", "#14161A")
STEEL = ("steel", "#2D323A")


def build():
    parts = []
    # Folding steel tripod stand and elevated PA speaker cabinet
    parts.append(s3d.at(s3d.material(s3d.box("tripod_leg_1", 44, 480, 44), *STEEL), z=161, rx=42))
    parts.append(s3d.at(s3d.material(s3d.box("tripod_leg_2", 44, 480, 44), *STEEL), z=161, rx=42, rz=120))
    parts.append(s3d.at(s3d.material(s3d.box("tripod_leg_3", 44, 480, 44), *STEEL), z=161, rx=42, rz=240))
    parts.append(s3d.at(s3d.material(s3d.cylinder("pole_4", 48, 920), *STEEL), z=160))
    parts.append(s3d.at(s3d.material(s3d.box("cab_5", 460, 380, 660), *CAB), z=1020))
    parts.append(s3d.at(s3d.material(s3d.cylinder("woofer_6", 300, 26), *CONE), y=-188, z=1230, rx=90))
    parts.append(s3d.at(s3d.material(s3d.torus("ring_7", 300, 20), *NEON), y=-196, z=1230, rx=90))
    parts.append(s3d.at(s3d.material(s3d.box("horn_8", 260, 30, 120), *TRIM), y=-194, z=1530))
    return s3d.assembly("disco_speaker_tripod_dj", *parts)
