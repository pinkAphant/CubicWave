"""90s smart-card & coin hybrid pedestal parking meter (280x240x1440mm)."""
import sand3d as s3d

BODY = ("painted_metal", "#343A40")
ACCENT = ("painted_metal", "#4CC9F0")
METAL = ("aluminium", "#ADB5BD")
GLASS = ("glass", "#DFF2F8")
STEEL = ("steel", "#262A30")
LIGHT = ("light", "#FF3B30")


def build():
    parts = []
    # Base flange and galvanized steel mounting post
    parts.append(s3d.material(s3d.cylinder("flange_1", 160, 36), *STEEL))
    parts.append(s3d.at(s3d.material(s3d.cylinder("post_2", 64, 960), *METAL), z=36))
    # Sloped digital meter housing with card/coin interface
    parts.append(s3d.at(s3d.material(s3d.box("vault_3", 190, 170, 240), *STEEL), z=960))
    parts.append(s3d.at(s3d.material(s3d.box("head_body_4", 210, 190, 210), *BODY), z=1190, rx=-10))
    parts.append(s3d.at(s3d.material(s3d.box("lcd_win_5", 140, 24, 96), *GLASS), y=-96, z=1280, rx=-10))
    parts.append(s3d.at(s3d.material(s3d.box("slot_plate_6", 110, 24, 100), *ACCENT), y=-90, z=1030))
    return s3d.assembly("parking_meter_smart_card", *parts)
