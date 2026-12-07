"""Heavy-duty armored coin-vault downtown parking meter (260x220x1340mm)."""
import sand3d as s3d

BODY = ("painted_metal", "#2B3038")
ACCENT = ("painted_metal", "#F4B400")
METAL = ("aluminium", "#8D99AE")
GLASS = ("glass", "#DFF2F8")
STEEL = ("steel", "#262A30")
LIGHT = ("light", "#FF3B30")


def build():
    parts = []
    # Base flange and galvanized steel mounting post
    parts.append(s3d.material(s3d.cylinder("flange_1", 160, 36), *STEEL))
    parts.append(s3d.at(s3d.material(s3d.cylinder("post_2", 64, 960), *METAL), z=36))
    # Heavy armored coin vault and hooded meter head
    parts.append(s3d.at(s3d.material(s3d.box("armor_vault_3", 240, 210, 300), *BODY), z=920))
    parts.append(s3d.at(s3d.material(s3d.box("armor_hood_4", 220, 200, 160), *ACCENT), z=1220))
    parts.append(s3d.at(s3d.material(s3d.box("window_5", 120, 214, 90), *GLASS), z=1250))
    return s3d.assembly("parking_meter_armored_vault", *parts)
