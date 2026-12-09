"""Stylized low-poly retro steel-box ticket booth seated at z=0."""
import sand3d as s3d

METAL = ("painted_metal", "#429894")
GLASS = ("glass", "#8eb2c4")
ALUM = ("aluminium", "#c8d0d8")
DARK = ("painted_metal", "#22262C")


def build():
    parts = []
    # Base plinth (1300 x 1300 x 120)
    plinth = s3d.at(s3d.material(s3d.box("booth_plinth", 1300, 1300, 120), *DARK), z=0)
    parts.append(plinth)

    # Four corner posts (z=120..2280)
    for name, px, py in [
        ("post_fl", -610, -610),
        ("post_fr", 610, -610),
        ("post_bl", -610, 610),
        ("post_br", 610, 610),
    ]:
        post = s3d.at(s3d.material(s3d.box(name, 80, 80, 2160), *METAL), x=px, y=py, z=120)
        parts.append(post)

    # Lower wall panels (z=120..1020) + aluminum kickplate
    wall_back = s3d.at(s3d.material(s3d.box("wall_back", 1140, 40, 900), *METAL), y=610, z=120)
    wall_l = s3d.at(s3d.material(s3d.box("wall_left", 40, 1140, 900), *METAL), x=-610, z=120)
    wall_r = s3d.at(s3d.material(s3d.box("wall_right", 40, 1140, 900), *METAL), x=610, z=120)
    kick = s3d.at(s3d.material(s3d.box("kickplate_front", 1140, 24, 180), *ALUM), y=-610, z=120)
    parts.extend([wall_back, wall_l, wall_r, kick])

    # Front counter ledge (z=1020..1080)
    counter = s3d.at(s3d.material(s3d.box("front_counter", 1220, 220, 60), *ALUM), y=-580, z=1020)
    parts.append(counter)

    # Sliding glass pass-through sash (z=1080..2040)
    sash_glass = s3d.at(s3d.material(s3d.box("sash_glass", 1100, 16, 920), *GLASS), y=-610, z=1080)
    sash_rail = s3d.at(s3d.material(s3d.box("sash_rail", 1140, 40, 50), *ALUM), y=-610, z=2000)
    parts.extend([sash_glass, sash_rail])

    # Flat overhang roof (z=2280..2400)
    roof = s3d.at(s3d.material(s3d.box("overhang_roof", 1300, 1300, 120), *METAL), z=2280)
    parts.append(roof)

    return s3d.assembly("ev_ticket_booth_retro_steel_box", *parts)
