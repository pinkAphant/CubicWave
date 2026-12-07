"""Illuminated globe-top Mojave highway service pump (740x560x2040mm)."""
import sand3d as s3d

BODY = ("painted_metal", "#C86222")
TRIM = ("painted_metal", "#EFE6CE")
CHROME = ("chrome", "#CFD6DC")
GLASS = ("glass", "#DCF2F6")
GLOW = ("light", "#FFB842")
RUBBER = ("rubber", "#1E2024")


def build():
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box("island_plinth", 740, 560, 120), *CHROME), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("pump_cabinet", 660, 480, 1500), *BODY), z=120))
    parts.append(s3d.at(s3d.material(s3d.box("front_panel_trim", 580, 20, 680), *TRIM), y=-246, z=240))
    parts.append(s3d.at(s3d.material(s3d.box("dial_bezel", 560, 28, 300), *CHROME), y=-250, z=1200))
    parts.append(s3d.at(s3d.material(s3d.box("meter_glow", 500, 14, 240), *GLOW), y=-254, z=1230))
    parts.append(s3d.at(s3d.material(s3d.box("nozzle_holster", 68, 120, 260), *CHROME), x=350, z=842))
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("fuel_hose", 42, 1036), *RUBBER), x=382, y=-20, z=220))
    with s3d.facets(12):
        parts.append(s3d.at(s3d.material(s3d.cylinder("globe_neck", 160, 80), *CHROME), z=1620))
        parts.append(s3d.at(s3d.material(s3d.sphere("brand_globe", 340), *GLOW), z=1690))
    return s3d.assembly("gas_pump_globe_highway", *parts)
