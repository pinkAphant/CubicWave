"""Symmetric 5-seat corner L-sectional sofa occupying +X/+Y corner."""
import sand3d as s3d

STEEL = ("steel", "#353A40")
BASE = ("fabric", "#3D5266")
CUSHION = ("fabric", "#486077")


def build():
    parts = []
    # Dark steel stub legs (50 x 50 x 80 at z=0)
    leg_coords = [
        (-1190, 430), (-1190, 1190), (0, 430), (0, 1190),
        (1190, 1190), (430, 430), (430, -1190), (1190, -1190),
    ]
    for lx, ly in leg_coords:
        parts.append(s3d.at(s3d.material(s3d.box(f"stub_leg_{lx}_{ly}", 50, 50, 80), *STEEL), x=lx, y=ly, z=0))

    # L-shaped upholstered base chassis (z=80..270)
    chassis_y = s3d.at(s3d.material(s3d.box("chassis_y_leg", 2500, 880, 190), *BASE), x=0, y=810, z=80)
    chassis_x = s3d.at(s3d.material(s3d.box("chassis_x_leg", 880, 1620, 190), *BASE), x=810, y=-440, z=80)
    parts.extend([chassis_y, chassis_x])

    # Outer end arms (z=266..550, inset 4 mm from backrest outer faces and stepped in Z)
    arm_l = s3d.at(s3d.material(s3d.box("end_arm_left", 160, 872, 284), *BASE), x=-1166, y=806, z=266)
    arm_r = s3d.at(s3d.material(s3d.box("end_arm_right", 872, 160, 284), *BASE), x=806, y=-1166, z=266)
    parts.extend([arm_l, arm_r])

    # Continuous L-backrest (180 mm thick, z=270..850)
    back_y = s3d.at(s3d.material(s3d.box("backrest_y", 2500, 180, 580), *BASE), x=0, y=1160, z=270)
    back_x = s3d.at(s3d.material(s3d.box("backrest_x", 180, 2320, 580), *BASE), x=1160, y=-90, z=270)
    parts.extend([back_y, back_x])

    # 5 distinct chamfered seat cushions (seat top z=430)
    c_corner = s3d.at(s3d.material(s3d.box("seat_cushion_corner", 700, 700, 160), *CUSHION), x=720, y=720, z=270)
    c_y1 = s3d.at(s3d.material(s3d.box("seat_cushion_y1", 710, 700, 160), *CUSHION), x=-730, y=720, z=270)
    c_y2 = s3d.at(s3d.material(s3d.box("seat_cushion_y2", 710, 700, 160), *CUSHION), x=0, y=720, z=270)
    c_x1 = s3d.at(s3d.material(s3d.box("seat_cushion_x1", 700, 710, 160), *CUSHION), x=720, y=0, z=270)
    c_x2 = s3d.at(s3d.material(s3d.box("seat_cushion_x2", 700, 710, 160), *CUSHION), x=720, y=-730, z=270)
    parts.extend([c_corner, c_y1, c_y2, c_x1, c_x2])

    # 5 matching angled back cushions (z=430..810)
    for idx, bx in enumerate((-730, 0, 700)):
        parts.append(
            s3d.at(s3d.material(s3d.box(f"back_cushion_y_{idx}", 680, 160, 380), *CUSHION), x=bx, y=990, z=430, rx=-10)
        )
    for idx, by in enumerate((0, -730)):
        parts.append(
            s3d.at(s3d.material(s3d.box(f"back_cushion_x_{idx}", 160, 680, 380), *CUSHION), x=990, y=by, z=430, ry=10)
        )

    return s3d.assembly("sectional_l_corner_5seat", *parts)
