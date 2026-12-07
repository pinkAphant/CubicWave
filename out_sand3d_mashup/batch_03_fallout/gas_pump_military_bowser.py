"""Armored olive-drab military airfield fuel bowser pump (840x640x1760mm)."""
import sand3d as s3d

BODY = ("painted_metal", "#4B583E")
TRIM = ("painted_metal", "#2C3028")
CHROME = ("chrome", "#CFD6DC")
GLASS = ("glass", "#DCF2F6")
GLOW = ("light", "#6BFF78")
RUBBER = ("rubber", "#1E2024")


def build():
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box("island_plinth", 840, 640, 120), *CHROME), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("pump_cabinet", 760, 560, 1420), *BODY), z=120))
    parts.append(s3d.at(s3d.material(s3d.box("front_panel_trim", 680, 20, 646), *TRIM), y=-286, z=240))
    parts.append(s3d.at(s3d.material(s3d.box("dial_bezel", 660, 28, 300), *CHROME), y=-290, z=1120))
    parts.append(s3d.at(s3d.material(s3d.box("meter_glow", 600, 14, 240), *GLOW), y=-294, z=1150))
    parts.append(s3d.at(s3d.material(s3d.box("nozzle_holster", 68, 120, 260), *CHROME), x=400, z=800))
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("fuel_hose", 42, 985), *RUBBER), x=432, y=-20, z=220))
    parts.append(s3d.at(s3d.material(s3d.box("top_cap", 800, 600, 140), *TRIM), z=1540))
    parts.append(s3d.at(s3d.material(s3d.box("top_sign_glow", 700, 20, 84), *GLOW), y=-306, z=1568))
    return s3d.assembly("gas_pump_military_bowser", *parts)
