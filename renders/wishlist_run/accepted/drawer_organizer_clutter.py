"""Five-compartment oak junk-drawer organizer stocked with stationery."""
import sand3d as s3d

OAK = ("oak", "#B88A56")
PAPER = ("plastic", "#F4F2EC")
BLUE = ("plastic", "#2B5FA8")
YELLOW = ("plastic", "#F2C94C")
STEEL = ("brushed_steel", "#B8C0C8")
COPPER = ("copper", "#C07A48")
RUBBER = ("rubber", "#C8443A")


def build():
    parts = []
    # Five-compartment oak tray (285 x 195 x 42 mm)
    parts.append(s3d.at(s3d.material(s3d.box("tray_floor", 285, 195, 10), *OAK), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("tray_wall_front", 285, 10, 32), *OAK), y=-92, z=10))
    parts.append(s3d.at(s3d.material(s3d.box("tray_wall_back", 285, 10, 32), *OAK), y=92, z=10))
    parts.append(s3d.at(s3d.material(s3d.box("tray_wall_left", 10, 175, 32), *OAK), x=-137, z=10))
    parts.append(s3d.at(s3d.material(s3d.box("tray_wall_right", 10, 175, 32), *OAK), x=137, z=10))
    parts.append(s3d.at(s3d.material(s3d.box("divider_1", 8, 175, 28), *OAK), x=-48, z=10))
    parts.append(s3d.at(s3d.material(s3d.box("divider_2", 8, 175, 28), *OAK), x=48, z=10))

    # Pens & highlighter in left compartment
    with s3d.facets(6):
        parts.append(s3d.at(s3d.material(s3d.cylinder("pen_blue", 10, 145), *BLUE), x=-110, y=-55, z=16, rx=90))
        parts.append(s3d.at(s3d.material(s3d.cylinder("pen_black", 10, 145), *PAPER), x=-88, y=-50, z=16, rx=90))
        parts.append(s3d.at(s3d.material(s3d.cylinder("highlighter_yellow", 16, 135), *YELLOW), x=-68, y=-45, z=18, rx=90))

    # Scissors in center compartment
    parts.append(s3d.at(s3d.material(s3d.box("scissor_blade_1", 12, 110, 6), *STEEL), x=-12, y=0, z=14, rz=8))
    parts.append(s3d.at(s3d.material(s3d.box("scissor_blade_2", 12, 110, 6), *STEEL), x=12, y=0, z=14, rz=-8))
    parts.append(s3d.at(s3d.material(s3d.box("scissor_handle_1", 22, 42, 10), *RUBBER), x=-18, y=68, z=14, rz=12))
    parts.append(s3d.at(s3d.material(s3d.box("scissor_handle_2", 22, 42, 10), *RUBBER), x=18, y=68, z=14, rz=-12))

    # Loose coins in right compartment
    with s3d.facets(6):
        parts.append(s3d.at(s3d.material(s3d.cylinder("coin_1", 22, 4), *COPPER), x=75, y=-30, z=10))
        parts.append(s3d.at(s3d.material(s3d.cylinder("coin_2", 22, 4), *COPPER), x=105, y=-15, z=10))
        parts.append(s3d.at(s3d.material(s3d.cylinder("coin_3", 22, 4), *COPPER), x=90, y=15, z=14))
        parts.append(s3d.at(s3d.material(s3d.sphere("rubber_band_ball", 36), *RUBBER), x=85, y=50, z=10))

    return s3d.assembly("drawer_organizer_clutter", *parts)
