"""Silent night-glide faceted owl swooping with wide rounded plank wings (1160x520x240mm)."""
import sand3d as s3d

CREAM = ("fabric", "#EAE3D2")
WALNUT = ("walnut", "#6E4A2E")
BIRCH = ("birch", "#D6B07E")
EYE_BLK = ("glossy_plastic", "#141618")


def build():
    parts = []
    # Stout cream-and-walnut body (y=-130..+160, z=40..160)
    parts.append(s3d.at(s3d.material(s3d.box("owl_body", 140, 290, 120), *CREAM), y=15, z=40))

    # Twin extended clawed talons seated at z=0
    parts.append(s3d.at(s3d.material(s3d.box("talon_left", 36, 76, 56), *BIRCH), x=-42, y=64, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("talon_right", 36, 76, 56), *BIRCH), x=42, y=64, z=0))

    # Trailing fanned tail wedge
    parts.append(s3d.at(s3d.material(s3d.box("tail_fan", 156, 180, 20), *WALNUT), y=-207, z=74))

    # Broad blunt-tipped faceted wings spanning 1160 mm (max Z = 240 mm)
    parts.append(s3d.at(s3d.material(s3d.box("wing_inner_l", 280, 220, 28), *WALNUT), x=-160, y=20, z=86))
    parts.append(s3d.at(s3d.material(s3d.box("wing_inner_r", 280, 220, 28), *WALNUT), x=160, y=20, z=86))
    parts.append(s3d.at(s3d.material(s3d.box("wing_step_l", 50, 170, 130), *WALNUT), x=-280, y=30, z=90))
    parts.append(s3d.at(s3d.material(s3d.box("wing_step_r", 50, 170, 130), *WALNUT), x=280, y=30, z=90))
    parts.append(s3d.at(s3d.material(s3d.box("wing_outer_l", 320, 170, 26), *CREAM), x=-420, y=30, z=214))
    parts.append(s3d.at(s3d.material(s3d.box("wing_outer_r", 320, 170, 26), *CREAM), x=420, y=30, z=214))

    # Flat heart-shaped cream facial disc, dark eyes, hooked beak (Y = -260..+260 = 520 mm)
    parts.append(s3d.at(s3d.material(s3d.box("facial_disc", 124, 30, 110), *CREAM), y=170, z=76))
    parts.append(s3d.at(s3d.material(s3d.box("eye_left", 24, 14, 24), *EYE_BLK), x=-28, y=184, z=122))
    parts.append(s3d.at(s3d.material(s3d.box("eye_right", 24, 14, 24), *EYE_BLK), x=28, y=184, z=122))
    parts.append(s3d.at(s3d.material(s3d.wedge("owl_beak", 24, 38, 30, top=0), *BIRCH), y=204, z=96))

    return s3d.assembly("wild_owl_swooping", *parts)
