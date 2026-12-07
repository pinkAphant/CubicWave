"""Blunt-faceted flying black crow soaring with wide spread wings (880x440x180mm)."""
import sand3d as s3d

VELVET = ("velvet", "#1C1E22")
LEATHER = ("leather", "#24272C")
EYE_GLOSS = ("glossy_plastic", "#101214")
BEAK = ("rubber", "#2D3036")


def build():
    parts = []
    # Sleek jet-black spindle body along Y (y=-110..+150, z=32..116)
    parts.append(s3d.at(s3d.material(s3d.box("crow_body", 96, 260, 84), *VELVET), y=20, z=32))

    # Tucked rear claws under belly seated at z=0
    parts.append(s3d.at(s3d.material(s3d.box("tucked_claws", 44, 48, 36), *BEAK), y=-30, z=0))

    # Fanned trapezoidal tail plank along -Y
    parts.append(s3d.at(s3d.material(s3d.box("tail_plank", 136, 130, 18), *LEATHER), y=-125, z=60))

    # Wide swept-forward plank wings (880 mm span, 180 mm max Z)
    parts.append(s3d.at(s3d.material(s3d.box("wing_inner_l", 240, 170, 26), *VELVET), x=-120, y=30, z=72))
    parts.append(s3d.at(s3d.material(s3d.box("wing_inner_r", 240, 170, 26), *VELVET), x=120, y=30, z=72))
    parts.append(s3d.at(s3d.material(s3d.box("wing_step_l", 32, 110, 90), *VELVET), x=-220, y=40, z=76))
    parts.append(s3d.at(s3d.material(s3d.box("wing_step_r", 32, 110, 90), *VELVET), x=220, y=40, z=76))
    parts.append(s3d.at(s3d.material(s3d.box("wing_outer_l", 240, 120, 26), *LEATHER), x=-320, y=50, z=154))
    parts.append(s3d.at(s3d.material(s3d.box("wing_outer_r", 240, 120, 26), *LEATHER), x=320, y=50, z=154))

    # Blocky head, eyes, and stout wedge charcoal beak (Y = -190..+250 = 440 mm)
    parts.append(s3d.at(s3d.material(s3d.box("crow_head", 64, 72, 60), *VELVET), y=160, z=64))
    parts.append(s3d.at(s3d.material(s3d.box("eye_left", 10, 12, 12), *EYE_GLOSS), x=-30, y=174, z=94))
    parts.append(s3d.at(s3d.material(s3d.box("eye_right", 10, 12, 12), *EYE_GLOSS), x=30, y=174, z=94))
    parts.append(s3d.at(s3d.material(s3d.wedge("crow_beak", 30, 62, 28, top=0), *BEAK), y=220, z=74))

    return s3d.assembly("wild_crow_flying", *parts)
