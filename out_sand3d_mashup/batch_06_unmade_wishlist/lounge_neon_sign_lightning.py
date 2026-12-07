"""Glowing yellow neon lightning bolt tabletop sign on acrylic stand (180x70x330 mm)."""
import sand3d as s3d

BASE = ("plastic", "#1E2024")
YELLOW = ("light", "#FFE138")


def build():
    parts = [
        s3d.chamfer(s3d.material(s3d.box("bolt_base", 150, 70, 22), *BASE), 4),
        s3d.at(s3d.material(s3d.box("bolt_bot", 28, 16, 150), *YELLOW), x=-12, z=22, ry=24),
        s3d.at(s3d.material(s3d.box("bolt_mid", 92, 16, 28), *YELLOW), z=155),
        s3d.at(s3d.material(s3d.box("bolt_top", 28, 16, 150), *YELLOW), x=14, z=170, ry=24),
    ]
    return s3d.assembly("lounge_neon_sign_lightning", *parts)
