"""Charred yakisugi and shoji tiled-coping garden wall with hinged wooden gate."""
import sand3d as s3d

YAKISUGU = ("oak", "#262528")
SHOJI = ("light", "#f2ead8")
STONE = ("rock", "#787a76")
PINE = ("pine", "#6e4d30")
COPING = ("ceramic", "#34383e")

WIDTH = 2000
DEPTH = 350
HEIGHT = 1650


def build():
    parts = []
    # Left stone post & right stone post
    parts.append(s3d.at(s3d.material(s3d.box("post_l", 220, DEPTH, HEIGHT), *STONE), x=-890, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("post_r", 220, DEPTH, HEIGHT), *STONE), x=890, z=0))

    # Left wall panel (shoji lower + yakisugi upper)
    parts.append(s3d.at(s3d.material(s3d.box("wall_l_base", 670, 120, 920), *YAKISUGU), x=-445, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("wall_l_shoji", 610, 136, 520), *SHOJI), x=-445, z=920))

    # Right wall panel
    parts.append(s3d.at(s3d.material(s3d.box("wall_r_base", 670, 120, 920), *YAKISUGU), x=445, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("wall_r_shoji", 610, 136, 520), *SHOJI), x=445, z=920))

    # Top tiled coping beam across posts and walls
    parts.append(s3d.at(s3d.material(s3d.box("coping_beam", WIDTH, DEPTH, 110), *COPING), z=1540))

    # Hinged wooden gate leaf (880 x 1520)
    gate_frame_l = s3d.at(s3d.material(s3d.box("gate_stile_l", 70, 56, 1520), *PINE), x=-405, z=0)
    gate_frame_r = s3d.at(s3d.material(s3d.box("gate_stile_r", 70, 56, 1520), *PINE), x=405, z=0)
    gate_rail_b = s3d.at(s3d.material(s3d.box("gate_rail_b", 740, 48, 90), *PINE), z=60)
    gate_rail_m = s3d.at(s3d.material(s3d.box("gate_rail_m", 740, 48, 90), *PINE), z=760)
    gate_rail_t = s3d.at(s3d.material(s3d.box("gate_rail_t", 740, 48, 90), *PINE), z=1430)
    gate_shoji = s3d.at(s3d.material(s3d.box("gate_shoji", 740, 32, 670), *SHOJI), z=850)
    parts.extend([gate_frame_l, gate_frame_r, gate_rail_b, gate_rail_m, gate_rail_t, gate_shoji])

    return s3d.assembly("shenmue_machiya_garden_wall_gate", *parts)
