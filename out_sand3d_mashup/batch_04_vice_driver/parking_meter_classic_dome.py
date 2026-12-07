"""Classic 80s cast-aluminium single-head mechanical parking meter (220x180x1320mm)."""
import sand3d as s3d

BODY = ("painted_metal", "#8E969E")
ACCENT = ("painted_metal", "#D62828")
METAL = ("aluminium", "#C8D0D8")
GLASS = ("glass", "#DFF2F8")
STEEL = ("steel", "#262A30")
LIGHT = ("light", "#FF3B30")


def build():
    parts = []
    # Base flange and galvanized steel mounting post
    parts.append(s3d.material(s3d.cylinder("flange_1", 160, 36), *STEEL))
    parts.append(s3d.at(s3d.material(s3d.cylinder("post_2", 64, 960), *METAL), z=36))
    # Classic cast-aluminium domed meter head
    parts.append(s3d.at(s3d.material(s3d.box("coin_vault_3", 150, 130, 190), *BODY), z=980))
    parts.append(s3d.at(s3d.material(s3d.dome("meter_dome_4", 168, 150), *BODY), z=1170))
    parts.append(s3d.at(s3d.material(s3d.box("dial_window_5", 104, 144, 88), *GLASS), z=1175))
    parts.append(s3d.at(s3d.material(s3d.box("expired_flag_6", 58, 18, 46), *LIGHT), y=-60, z=1195))
    parts.append(s3d.at(s3d.material(s3d.cylinder("coin_handle_7", 34, 48), *METAL), x=85, z=1070, ry=90))
    return s3d.assembly("parking_meter_classic_dome", *parts)
