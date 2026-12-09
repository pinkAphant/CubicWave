"""Acrylic-backed neon flamingo sign with curved neck and single-leg stance."""
import sand3d as s3d

STEEL = ("steel", "#30343A")
GLASS = ("glass", "#D4EEF4")
NEON = ("light", "#FF4E8A")


def build():
    parts = []
    # Steel base bar seated at z=0
    parts.append(s3d.at(s3d.material(s3d.box("steel_base_bar", 420, 65, 24), *STEEL), z=0))

    # Acrylic backing plate (z=24..604)
    parts.append(s3d.at(s3d.material(s3d.box("acrylic_backing", 420, 12, 580), *GLASS), y=22, z=24))

    # Glowing neon flamingo body, curved neck, head, beak, and single leg
    parts.append(s3d.at(s3d.material(s3d.box("flamingo_body", 180, 16, 110), *NEON), x=-20, y=8, z=220))
    parts.append(s3d.at(s3d.material(s3d.box("flamingo_neck", 36, 16, 220), *NEON), x=60, y=8, z=280))
    parts.append(s3d.at(s3d.material(s3d.box("flamingo_head", 72, 16, 64), *NEON), x=60, y=8, z=480))
    parts.append(s3d.at(s3d.material(s3d.box("flamingo_beak", 48, 16, 24), *NEON), x=114, y=8, z=490))
    parts.append(s3d.at(s3d.material(s3d.box("flamingo_leg", 24, 16, 220), *NEON), x=-20, y=8, z=24))

    return s3d.assembly("neon_sign_flamingo", *parts)
