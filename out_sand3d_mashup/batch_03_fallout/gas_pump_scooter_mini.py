"""Compact mini-size diner courtyard scooter coolant pump (540x440x1460mm)."""
import sand3d as s3d

BODY = ("painted_metal", "#D44868")
TRIM = ("painted_metal", "#F0E8D8")
CHROME = ("chrome", "#CFD6DC")
GLASS = ("glass", "#DCF2F6")
GLOW = ("light", "#FF86B4")
RUBBER = ("rubber", "#1E2024")


def build():
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box("island_plinth", 540, 440, 120), *CHROME), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("pump_cabinet", 460, 360, 920), *BODY), z=120))
    parts.append(s3d.at(s3d.material(s3d.box("front_panel_trim", 380, 20, 436), *TRIM), y=-186, z=240))
    parts.append(s3d.at(s3d.material(s3d.box("dial_bezel", 360, 28, 300), *CHROME), y=-190, z=620))
    parts.append(s3d.at(s3d.material(s3d.box("meter_glow", 300, 14, 240), *GLOW), y=-194, z=650))
    parts.append(s3d.at(s3d.material(s3d.box("nozzle_holster", 68, 120, 260), *CHROME), x=250, z=540))
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("fuel_hose", 42, 665), *RUBBER), x=282, y=-20, z=220))
    with s3d.facets(12):
        parts.append(s3d.at(s3d.material(s3d.cylinder("globe_neck", 160, 80), *CHROME), z=1040))
        parts.append(s3d.at(s3d.material(s3d.sphere("brand_globe", 340), *GLOW), z=1110))
    return s3d.assembly("gas_pump_scooter_mini", *parts)
