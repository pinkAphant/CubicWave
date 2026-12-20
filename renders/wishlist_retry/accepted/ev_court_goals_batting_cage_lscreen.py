"""L-shaped wheeled pitcher protective batting cage screen."""
import sand3d as s3d

STEEL = ("steel", "#C4CCD4")
FABRIC = ("fabric", "#22262A")
RUBBER = ("rubber", "#1E2024")

W, D, H = 2100, 1050, 2150


def build():
    parts = []
    # Wheeled base rails at z=0..60
    parts.append(s3d.at(s3d.material(s3d.box("wheel_rail_front", 2060, 60, 60), *STEEL), y=-495, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("wheel_rail_rear", 2060, 60, 60), *STEEL), y=495, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("wheel_rail_left", 60, 930, 60), *STEEL), x=-1020, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("wheel_rail_right", 60, 930, 60), *STEEL), x=1020, z=0))

    # 4 corner posts (60 x 60 x 2090)
    for name, px, py in [
        ("post_front_left", -1020, -495),
        ("post_front_right", 1020, -495),
        ("post_rear_left", -1020, 495),
        ("post_rear_right", 1020, 495),
    ]:
        parts.append(s3d.at(s3d.material(s3d.box(name, 60, 60, 2090), *STEEL), x=px, y=py, z=60))

    # Top perimeter beams at z=2110..2150
    parts.append(s3d.at(s3d.material(s3d.box("top_beam_front", 1980, 50, 40), *STEEL), y=-495, z=2110))
    parts.append(s3d.at(s3d.material(s3d.box("top_beam_rear", 1980, 50, 40), *STEEL), y=495, z=2110))
    parts.append(s3d.at(s3d.material(s3d.box("top_beam_left", 50, 930, 40), *STEEL), x=-1020, z=2110))
    parts.append(s3d.at(s3d.material(s3d.box("top_beam_right", 50, 930, 40), *STEEL), x=1020, z=2110))

    # Taut dark fabric netting panels (20 mm thick)
    parts.append(s3d.at(s3d.material(s3d.box("net_panel_front", 1980, 20, 2050), *FABRIC), y=-495, z=60))
    parts.append(s3d.at(s3d.material(s3d.box("net_panel_rear", 1980, 20, 2050), *FABRIC), y=495, z=60))
    parts.append(s3d.at(s3d.material(s3d.box("net_panel_left", 20, 930, 2050), *FABRIC), x=-1020, z=60))
    parts.append(s3d.at(s3d.material(s3d.box("net_panel_right", 20, 930, 2050), *FABRIC), x=1020, z=60))

    return s3d.assembly("ev_court_goals_batting_cage_lscreen", *parts)
