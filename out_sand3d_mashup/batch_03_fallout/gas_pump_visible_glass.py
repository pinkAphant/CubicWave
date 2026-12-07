"""Vintage glass-cylinder visible-tank coolant pump (680x540x2140mm)."""
import sand3d as s3d

BODY = ("painted_metal", "#B83A24")
TRIM = ("painted_metal", "#D8A838")
CHROME = ("chrome", "#CFD6DC")
GLASS = ("glass", "#DCF2F6")
GLOW = ("light", "#FFCC48")
RUBBER = ("rubber", "#1E2024")


def build():
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box("island_plinth", 680, 540, 120), *CHROME), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("pump_cabinet", 600, 460, 1600), *BODY), z=120))
    parts.append(s3d.at(s3d.material(s3d.box("front_panel_trim", 520, 20, 722), *TRIM), y=-236, z=240))
    parts.append(s3d.at(s3d.material(s3d.box("dial_bezel", 500, 28, 300), *CHROME), y=-240, z=1300))
    parts.append(s3d.at(s3d.material(s3d.box("meter_glow", 440, 14, 240), *GLOW), y=-244, z=1330))
    parts.append(s3d.at(s3d.material(s3d.box("nozzle_holster", 68, 120, 260), *CHROME), x=320, z=894))
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("fuel_hose", 42, 1100), *RUBBER), x=352, y=-20, z=220))
    with s3d.facets(12):
        parts.append(s3d.at(s3d.material(s3d.cylinder("glass_tank", 360, 340), *GLASS), z=1720))
        parts.append(s3d.at(s3d.material(s3d.cylinder("coolant_fluid", 310, 220), *GLOW), z=1740))
        parts.append(s3d.at(s3d.material(s3d.cone("tank_cap", 400, 120, d2=60), *BODY), z=2060))
    return s3d.assembly("gas_pump_visible_glass", *parts)
