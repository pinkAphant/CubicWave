"""Folding canvas camp chair with mesh cupholder armrest."""
import sand3d as s3d

STEEL = ("steel", "#585E66")
FABRIC = ("fabric", "#2357A8")
CUP = ("fabric", "#1E2024")


def build():
    parts = []
    for sx in (-280, 280):
        parts.append(s3d.at(s3d.material(s3d.box(f"leg_f_{sx}", 28, 28, 460), *STEEL), x=sx, y=-240, z=0))
        parts.append(s3d.at(s3d.material(s3d.box(f"leg_b_{sx}", 28, 28, 880), *STEEL), x=sx, y=240, z=0))
        parts.append(s3d.at(s3d.material(s3d.box(f"side_rail_{sx}", 28, 500, 28), *STEEL), x=sx, z=440))
        parts.append(s3d.at(s3d.material(s3d.box(f"armrest_{sx}", 44, 320, 24), *CUP), x=sx, y=-40, z=620))
        parts.append(s3d.at(s3d.material(s3d.box(f"arm_post_{sx}", 24, 24, 180), *STEEL), x=sx, y=-160, z=440))
    parts.append(s3d.at(s3d.material(s3d.box("front_cross", 560, 28, 28), *STEEL), y=-240, z=180))
    parts.append(s3d.at(s3d.material(s3d.box("back_cross", 560, 28, 28), *STEEL), y=240, z=840))
    parts.append(s3d.at(s3d.material(s3d.box("seat_fabric", 540, 460, 24), *FABRIC), z=450))
    parts.append(s3d.at(s3d.material(s3d.box("back_fabric", 540, 24, 380), *FABRIC), y=220, z=470))
    return s3d.assembly("hobby_folding_camp_chair_arm", *parts)
