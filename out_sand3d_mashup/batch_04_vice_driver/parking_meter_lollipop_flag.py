"""Retro round lollipop-head parking meter with expired red flag (240x160x1300mm)."""
import sand3d as s3d

BODY = ("painted_metal", "#6B8E9B")
ACCENT = ("painted_metal", "#D90429")
METAL = ("aluminium", "#CFD6DC")
GLASS = ("glass", "#DFF2F8")
STEEL = ("steel", "#262A30")
LIGHT = ("light", "#FF3B30")


def build():
    parts = []
    # Base flange and galvanized steel mounting post
    parts.append(s3d.material(s3d.cylinder("flange_1", 160, 36), *STEEL))
    parts.append(s3d.at(s3d.material(s3d.cylinder("post_2", 64, 960), *METAL), z=36))
    # Circular lollipop meter head with red violation flag
    parts.append(s3d.at(s3d.material(s3d.cylinder("collar_3", 96, 80), *STEEL), z=980))
    parts.append(s3d.at(s3d.material(s3d.cylinder("head_disc_4", 220, 120), *BODY), z=1180, rx=90))
    parts.append(s3d.at(s3d.material(s3d.cylinder("dial_glass_5", 164, 132), *GLASS), z=1180, rx=90))
    parts.append(s3d.at(s3d.material(s3d.box("expired_flag_6", 84, 24, 52), *LIGHT), y=-56, z=1190))
    return s3d.assembly("parking_meter_lollipop_flag", *parts)
