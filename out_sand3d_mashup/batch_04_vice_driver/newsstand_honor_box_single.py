"""Single coin-op metal sidewalk newspaper honor box (480x420x1160mm)."""
import sand3d as s3d

BODY = ("painted_metal", "#1D4E89")
ACCENT = ("painted_metal", "#F79256")
TRIM = ("painted_metal", "#EAECEF")
GLASS = ("glass", "#DFF0F5")
STEEL = ("steel", "#262A30")
PAPER = ("plastic", "#F2EFE9")
LIGHT = ("light", "#FFE45E")


def build():
    parts = []
    # Coin-op newspaper honor box with pedestal, glass door, and coin mech
    parts.append(s3d.material(s3d.box("base_plate_1", 480, 420, 40), *STEEL))
    parts.append(s3d.at(s3d.material(s3d.box("pedestal_2", 220, 220, 360), *STEEL), z=40))
    parts.append(s3d.at(s3d.material(s3d.box("cabinet_3", 480, 380, 620), *BODY), z=400))
    parts.append(s3d.at(s3d.material(s3d.box("window_4", 390, 24, 340), *GLASS), y=-192, z=540))
    parts.append(s3d.at(s3d.material(s3d.box("paper_stack_5", 350, 260, 240), *PAPER), z=440))
    parts.append(s3d.at(s3d.material(s3d.box("coin_box_6", 160, 140, 180), *ACCENT), x=140, y=-120, z=1020))
    parts.append(s3d.at(s3d.material(s3d.box("handle_7", 140, 40, 28), *TRIM), y=-210, z=930))
    return s3d.assembly("newsstand_honor_box_single", *parts)
