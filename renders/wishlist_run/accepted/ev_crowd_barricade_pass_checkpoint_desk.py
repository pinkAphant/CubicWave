"""Portable backstage security podium with lanyard hook board and clipboard shelf."""
import sand3d as s3d

METAL = ("painted_metal", "#262A30")
STEEL = ("steel", "#3A4048")
PAPER = ("plastic", "#EAE6DC")
ACCENT = ("painted_metal", "#C83228")


def build():
    parts = []
    # Portable security podium (1400 x 780 x 1120 mm)
    parts.append(s3d.at(s3d.material(s3d.box("desk_top", 1400, 780, 44), *METAL), z=1000))
    parts.append(s3d.at(s3d.material(s3d.box("desk_leg_l", 64, 64, 1000), *STEEL), x=-640, y=-330))
    parts.append(s3d.at(s3d.material(s3d.box("desk_leg_r", 64, 64, 1000), *STEEL), x=640, y=-330))
    parts.append(s3d.at(s3d.material(s3d.box("desk_back", 1320, 36, 720), *METAL), y=350, z=280))
    parts.append(s3d.at(s3d.material(s3d.box("lanyard_board", 320, 28, 360), *ACCENT), x=420, y=320, z=1044))
    parts.append(s3d.at(s3d.material(s3d.box("clipboard", 220, 300, 16), *PAPER), x=-320, y=-40, z=1044))
    return s3d.assembly("ev_crowd_barricade_pass_checkpoint_desk", *parts)
