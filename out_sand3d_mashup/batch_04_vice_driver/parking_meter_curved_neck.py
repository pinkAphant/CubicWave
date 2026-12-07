"""Promenade curved-neck pastel parking meter (280x200x1400mm)."""
import sand3d as s3d

BODY = ("painted_metal", "#48C4C8")
ACCENT = ("painted_metal", "#FF5DA2")
METAL = ("aluminium", "#DCE2E8")
GLASS = ("glass", "#DFF2F8")
STEEL = ("steel", "#262A30")
LIGHT = ("light", "#FF3B30")


def build():
    parts = []
    # Base flange and galvanized steel mounting post
    parts.append(s3d.material(s3d.cylinder("flange_1", 160, 36), *STEEL))
    parts.append(s3d.at(s3d.material(s3d.cylinder("post_2", 64, 960), *METAL), z=36))
    # Classic cast-aluminium domed meter head
    parts.append(s3d.at(s3d.material(s3d.box("neck_3", 120, 70, 120), *METAL), x=30, z=960, ry=20))
    parts.append(s3d.at(s3d.material(s3d.box("coin_vault_4", 150, 130, 190), *BODY), x=60, z=980))
    parts.append(s3d.at(s3d.material(s3d.dome("meter_dome_5", 168, 150), *BODY), x=60, z=1170))
    parts.append(s3d.at(s3d.material(s3d.box("dial_window_6", 104, 144, 88), *GLASS), x=60, z=1175))
    parts.append(s3d.at(s3d.material(s3d.box("expired_flag_7", 58, 18, 46), *LIGHT), x=60, y=-60, z=1195))
    parts.append(s3d.at(s3d.material(s3d.cylinder("coin_handle_8", 34, 48), *METAL), x=145, z=1070, ry=90))
    return s3d.assembly("parking_meter_curved_neck", *parts)
