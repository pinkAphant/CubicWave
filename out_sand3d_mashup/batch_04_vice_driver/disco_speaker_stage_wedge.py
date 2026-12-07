"""Angled trapezoidal floor stage monitor wedge speaker (640x480x380mm)."""
import sand3d as s3d

CAB = ("painted_metal", "#22262C")
TRIM = ("painted_metal", "#495057")
NEON = ("light", "#00E5FF")
CONE = ("rubber", "#14161A")
STEEL = ("steel", "#2D323A")


def build():
    parts = []
    # Angled floor monitor wedge cabinet with woofer and tweeter horn
    parts.append(s3d.material(s3d.box("base_pad_1", 640, 460, 40), *STEEL))
    parts.append(s3d.at(s3d.material(s3d.wedge("wedge_body_2", 640, 440, 340, top=160), *CAB), z=40))
    parts.append(s3d.at(s3d.material(s3d.cylinder("woofer_3", 240, 26), *CONE), x=-110, y=-100, z=210, rx=52))
    parts.append(s3d.at(s3d.material(s3d.torus("ring_4", 240, 20), *NEON), x=-110, y=-110, z=215, rx=52))
    parts.append(s3d.at(s3d.material(s3d.box("horn_mouth_5", 180, 32, 110), *TRIM), x=150, y=-105, z=225, rx=52))
    return s3d.assembly("disco_speaker_stage_wedge", *parts)
