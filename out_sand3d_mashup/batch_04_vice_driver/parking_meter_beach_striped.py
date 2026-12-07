"""Miami Beach coral-and-teal striped zone parking meter (230x190x1350mm)."""
import sand3d as s3d

BODY = ("painted_metal", "#F28482")
ACCENT = ("painted_metal", "#38B6FF")
METAL = ("aluminium", "#F5F7FA")
GLASS = ("glass", "#DFF2F8")
STEEL = ("steel", "#262A30")
LIGHT = ("light", "#FF3B30")


def build():
    parts = []
    # Base flange and galvanized steel mounting post
    parts.append(s3d.material(s3d.cylinder("flange_1", 160, 36), *STEEL))
    parts.append(s3d.at(s3d.material(s3d.cylinder("post_2", 64, 960), *METAL), z=36))
    parts.append(s3d.at(s3d.material(s3d.cylinder("stripe_3", 68, 90), *ACCENT), z=200))
    parts.append(s3d.at(s3d.material(s3d.cylinder("stripe_4", 68, 90), *ACCENT), z=440))
    parts.append(s3d.at(s3d.material(s3d.cylinder("stripe_5", 68, 90), *ACCENT), z=680))
    # Classic cast-aluminium domed meter head
    parts.append(s3d.at(s3d.material(s3d.box("coin_vault_6", 150, 130, 190), *BODY), z=980))
    parts.append(s3d.at(s3d.material(s3d.dome("meter_dome_7", 168, 150), *BODY), z=1170))
    parts.append(s3d.at(s3d.material(s3d.box("dial_window_8", 104, 144, 88), *GLASS), z=1175))
    parts.append(s3d.at(s3d.material(s3d.box("expired_flag_9", 58, 18, 46), *LIGHT), y=-60, z=1195))
    parts.append(s3d.at(s3d.material(s3d.cylinder("coin_handle_10", 34, 48), *METAL), x=85, z=1070, ry=90))
    return s3d.assembly("parking_meter_beach_striped", *parts)
