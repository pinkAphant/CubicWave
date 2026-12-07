"""Rusted wasteland salvaged hand-crank fuel pump (660x520x1780mm)."""
import sand3d as s3d

BODY = ("painted_metal", "#764230")
TRIM = ("painted_metal", "#686258")
CHROME = ("chrome", "#CFD6DC")
GLASS = ("glass", "#DCF2F6")
GLOW = ("light", "#D8A458")
RUBBER = ("rubber", "#1E2024")


def build():
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box("island_plinth", 660, 520, 120), *CHROME), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("pump_cabinet", 580, 440, 1440), *BODY), z=120))
    parts.append(s3d.at(s3d.material(s3d.box("front_panel_trim", 500, 20, 655), *TRIM), y=-226, z=240))
    parts.append(s3d.at(s3d.material(s3d.box("dial_bezel", 480, 28, 300), *CHROME), y=-230, z=1140))
    parts.append(s3d.at(s3d.material(s3d.box("meter_glow", 420, 14, 240), *GLOW), y=-234, z=1170))
    parts.append(s3d.at(s3d.material(s3d.box("nozzle_holster", 68, 120, 260), *CHROME), x=310, z=811))
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("fuel_hose", 42, 998), *RUBBER), x=342, y=-20, z=220))
    parts.append(s3d.at(s3d.material(s3d.box("top_cap", 620, 480, 140), *TRIM), z=1560))
    parts.append(s3d.at(s3d.material(s3d.box("top_sign_glow", 520, 20, 84), *GLOW), y=-246, z=1588))
    return s3d.assembly("gas_pump_wasteland_crank", *parts)
