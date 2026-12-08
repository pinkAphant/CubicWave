"""Upright standing Dracula coffin with hinged front lid and brass bat emblem."""
import sand3d as s3d

OAK = ("oak", "#2B1B15")
WALNUT = ("walnut", "#3D241C")
BRASS = ("brass", "#C89838")

WIDTH = 780
DEPTH = 480
HEIGHT = 2050


def build():
    parts = []
    # Stepped oak plinth seated at z=0
    plinth_1 = s3d.at(s3d.material(s3d.box("oak_plinth_base", WIDTH, DEPTH, 60), *OAK), z=0)
    plinth_2 = s3d.at(s3d.material(s3d.box("oak_plinth_step", WIDTH - 60, DEPTH - 40, 50), *OAK), z=60)
    parts.extend([plinth_1, plinth_2])

    # Tall hexagonal walnut casket shell (z=110..2050)
    shell_outer = s3d.at(s3d.material(s3d.box("walnut_coffin_shell", WIDTH - 40, DEPTH - 40, HEIGHT - 110), *WALNUT), z=110)
    shell_cav = s3d.at(s3d.box("coffin_shell_cavity", WIDTH - 120, DEPTH - 100, HEIGHT - 180), z=150)
    shell = s3d.cut(shell_outer, shell_cav)
    parts.append(shell)

    # Hinged front lid (offset 4 mm from shell front face to avoid coplanar z-fighting)
    lid_panel = s3d.at(s3d.material(s3d.box("coffin_front_lid", WIDTH - 120, 24, HEIGHT - 180), *WALNUT), y=-(DEPTH // 2 - 28), z=150)
    lid_trim_v = s3d.at(s3d.material(s3d.box("lid_brass_trim_v", 36, 16, HEIGHT - 260), *BRASS), y=-(DEPTH // 2 - 44), z=190)
    lid_trim_h = s3d.at(s3d.material(s3d.box("lid_brass_trim_h", WIDTH - 200, 16, 36), *BRASS), y=-(DEPTH // 2 - 44), z=1020)
    lid_group = s3d.group("coffin_lid_group", lid_panel, lid_trim_v, lid_trim_h)
    s3d.joint("coffin_lid_hinge", lid_group, on=s3d.bbox(shell, "-X-Y-Z"), axis="Z", range=(0, 105))
    parts.append(lid_group)

    # Brass bat emblem on lid
    bat_body = s3d.at(s3d.material(s3d.box("brass_bat_emblem", 140, 18, 90), *BRASS), y=-(DEPTH // 2 - 48), z=1380)
    bat_wing_l = s3d.at(s3d.material(s3d.box("brass_bat_wing_l", 160, 16, 110), *BRASS), x=-130, y=-(DEPTH // 2 - 48), z=1370)
    bat_wing_r = s3d.at(s3d.material(s3d.box("brass_bat_wing_r", 160, 16, 110), *BRASS), x=130, y=-(DEPTH // 2 - 48), z=1370)
    parts.extend([bat_body, bat_wing_l, bat_wing_r])

    return s3d.assembly("sd_vampire_coffin_upright_dracula_box", *parts)
