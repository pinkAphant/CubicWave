"""Lantern alley garden wall gate with hinged wooden gate and stone post."""
import sand3d as s3d

MAHOGANY = ("walnut", "#5C241C")
AMBER = ("light", "#E8A838")
STONE = ("concrete", "#7A7B78")
IRON = ("steel", "#2E3238")


def build():
    parts = []
    # Left stone post and right stone post (350 x 350 x 2000)
    parts.append(s3d.at(s3d.material(s3d.box("post_left", 350, 350, 2000), *STONE), x=-650, y=0, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("post_right", 350, 350, 2000), *STONE), x=650, y=0, z=0))

    # Left and right mahogany garden wall panels (570 wide x 120 thick x 1400 high)
    parts.append(s3d.at(s3d.material(s3d.box("wall_left", 570, 120, 1400), *MAHOGANY), x=-315, y=0, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("wall_right", 570, 120, 1400), *MAHOGANY), x=315, y=0, z=0))

    # Tiled coping caps on wall panels and posts
    parts.append(s3d.at(s3d.material(s3d.box("coping_left", 570, 180, 80), *STONE), x=-315, y=0, z=1400))
    parts.append(s3d.at(s3d.material(s3d.box("coping_right", 570, 180, 80), *STONE), x=315, y=0, z=1400))
    parts.append(s3d.at(s3d.material(s3d.box("coping_post_l", 370, 370, 80), *STONE), x=-650, y=0, z=1920))
    parts.append(s3d.at(s3d.material(s3d.box("coping_post_r", 370, 370, 80), *STONE), x=650, y=0, z=1920))

    # Hinged wooden gate frame (660 x 60 x 1360)
    gate_frame = s3d.at(s3d.material(s3d.box("gate_frame", 660, 60, 1360), *MAHOGANY), x=0, y=0, z=0)
    gate_open = s3d.at(s3d.box("gate_opening", 520, 100, 1180), x=0, y=0, z=90)
    gate = s3d.cut(gate_frame, gate_open)
    parts.append(gate)

    # Amber glass lantern on right post
    parts.append(s3d.at(s3d.material(s3d.box("lantern_glow", 160, 160, 220), *AMBER), x=650, y=-240, z=1560))
    parts.append(s3d.at(s3d.material(s3d.box("lantern_bracket", 40, 120, 40), *IRON), x=650, y=-120, z=1650))

    return s3d.assembly("shenmue_alley_garden_wall_gate", *parts)
