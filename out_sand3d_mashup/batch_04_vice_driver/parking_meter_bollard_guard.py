"""Curbside parking meter with twin yellow steel guard bollards (620x240x1340mm)."""
import sand3d as s3d

BODY = ("painted_metal", "#6C757D")
ACCENT = ("painted_metal", "#FFB703")
METAL = ("aluminium", "#D0D6DC")
GLASS = ("glass", "#DFF2F8")
STEEL = ("steel", "#262A30")
LIGHT = ("light", "#FF3B30")


def build():
    parts = []
    # Base flange and galvanized steel mounting post
    parts.append(s3d.material(s3d.cylinder("flange_1", 160, 36), *STEEL))
    parts.append(s3d.at(s3d.material(s3d.cylinder("post_2", 64, 960), *METAL), z=36))
    parts.append(s3d.at(s3d.material(s3d.cylinder("guard_base_3", 120, 30), *STEEL), x=-250))
    parts.append(s3d.at(s3d.material(s3d.cylinder("guard_post_4", 82, 860), *ACCENT), x=-250, z=30))
    parts.append(s3d.at(s3d.material(s3d.dome("guard_cap_5", 82, 40), *ACCENT), x=-250, z=890))
    parts.append(s3d.at(s3d.material(s3d.cylinder("guard_base_6", 120, 30), *STEEL), x=250))
    parts.append(s3d.at(s3d.material(s3d.cylinder("guard_post_7", 82, 860), *ACCENT), x=250, z=30))
    parts.append(s3d.at(s3d.material(s3d.dome("guard_cap_8", 82, 40), *ACCENT), x=250, z=890))
    # Classic cast-aluminium domed meter head
    parts.append(s3d.at(s3d.material(s3d.box("coin_vault_9", 150, 130, 190), *BODY), z=980))
    parts.append(s3d.at(s3d.material(s3d.dome("meter_dome_10", 168, 150), *BODY), z=1170))
    parts.append(s3d.at(s3d.material(s3d.box("dial_window_11", 104, 144, 88), *GLASS), z=1175))
    parts.append(s3d.at(s3d.material(s3d.box("expired_flag_12", 58, 18, 46), *LIGHT), y=-60, z=1195))
    parts.append(s3d.at(s3d.material(s3d.cylinder("coin_handle_13", 34, 48), *METAL), x=85, z=1070, ry=90))
    return s3d.assembly("parking_meter_bollard_guard", *parts)
