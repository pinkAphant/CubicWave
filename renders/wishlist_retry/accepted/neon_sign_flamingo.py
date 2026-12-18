"""Acrylic-backed neon flamingo sign on steel base bar."""
import sand3d as s3d

STEEL = ("steel", "#30343A")
GLASS = ("glass", "#D4EEF4")
NEON = ("light", "#FF4E8A")


def build():
    parts = []
    # Steel base bar seated at z=0
    parts.append(s3d.at(s3d.material(s3d.box("sign_base_bar", 420, 65, 24), *STEEL), z=0))
    # Acrylic backing plate
    parts.append(s3d.at(s3d.material(s3d.box("acrylic_backing", 380, 12, 596), *GLASS), y=18, z=24))
    # Glowing neon flamingo neck & body curves
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("flamingo_leg", 14, 220), *NEON), x=20, y=-12, z=120))
        parts.append(s3d.at(s3d.material(s3d.sphere("flamingo_body", 140), *NEON), x=20, y=-12, z=320))
        parts.append(s3d.at(s3d.material(s3d.torus("flamingo_neck", 160, 18), *NEON), x=-20, y=-12, z=440, rx=90))
        parts.append(s3d.at(s3d.material(s3d.sphere("flamingo_head", 48), *NEON), x=-80, y=-12, z=520))
    return s3d.assembly("neon_sign_flamingo", *parts)
