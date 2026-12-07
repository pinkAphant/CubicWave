"""Glowing green and pink neon saguaro cactus sign in terracotta base (210x70x340 mm)."""
import sand3d as s3d

POT = ("ceramic", "#B85A3A")
GREEN = ("light", "#3BFF6E")
PINK = ("light", "#FF4DA6")


def build():
    parts = []
    with s3d.facets(10):
        parts.append(s3d.material(s3d.cone("cactus_pot", 110, 56, 134), *POT))
    parts.extend([
        s3d.at(s3d.material(s3d.box("trunk", 28, 16, 260), *GREEN), z=56),
        s3d.at(s3d.material(s3d.box("arm_l_h", 64, 16, 24), *GREEN), x=-46, z=145),
        s3d.at(s3d.material(s3d.box("arm_l_v", 24, 16, 90), *GREEN), x=-68, z=160),
        s3d.at(s3d.material(s3d.box("arm_r_h", 64, 16, 24), *GREEN), x=46, z=180),
        s3d.at(s3d.material(s3d.box("arm_r_v", 24, 16, 80), *GREEN), x=68, z=195),
        s3d.at(s3d.material(s3d.box("flower_top", 28, 16, 22), *PINK), z=316),
    ])
    return s3d.assembly("lounge_neon_sign_cactus", *parts)
