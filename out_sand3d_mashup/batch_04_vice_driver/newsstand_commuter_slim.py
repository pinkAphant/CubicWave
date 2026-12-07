"""Slim steel commuter-rail free-weekly paper dispenser stand (560x440x1240mm)."""
import sand3d as s3d

BODY = ("painted_metal", "#2D6A4F")
ACCENT = ("painted_metal", "#95D5B2")
TRIM = ("painted_metal", "#F8F9FA")
GLASS = ("glass", "#DFF0F5")
STEEL = ("steel", "#262A30")
PAPER = ("plastic", "#F2EFE9")
LIGHT = ("light", "#FFE45E")


def build():
    parts = []
    # Coin-op newspaper honor box with pedestal, glass door, and coin mech
    parts.append(s3d.material(s3d.box("base_plate_1", 560, 420, 40), *STEEL))
    parts.append(s3d.at(s3d.material(s3d.box("pedestal_2", 220, 220, 360), *STEEL), z=40))
    parts.append(s3d.at(s3d.material(s3d.box("cabinet_3", 560, 380, 620), *BODY), z=400))
    parts.append(s3d.at(s3d.material(s3d.box("window_4", 470, 24, 340), *GLASS), y=-192, z=540))
    parts.append(s3d.at(s3d.material(s3d.box("paper_stack_5", 430, 260, 240), *PAPER), z=440))
    parts.append(s3d.at(s3d.material(s3d.box("coin_box_6", 160, 140, 180), *ACCENT), x=180, y=-120, z=1020))
    parts.append(s3d.at(s3d.material(s3d.box("handle_7", 140, 40, 28), *TRIM), y=-210, z=930))
    return s3d.assembly("newsstand_commuter_slim", *parts)
