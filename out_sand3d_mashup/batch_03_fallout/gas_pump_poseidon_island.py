"""Poseidon Energy green-and-gold twin-hose island pump (920x600x1920mm)."""
import sand3d as s3d

BODY = ("painted_metal", "#246B48")
TRIM = ("painted_metal", "#E4B838")
CHROME = ("chrome", "#CFD6DC")
GLASS = ("glass", "#DCF2F6")
GLOW = ("light", "#66FFB0")
RUBBER = ("rubber", "#1E2024")


def build():
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box("island_plinth", 920, 600, 120), *CHROME), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("pump_cabinet", 840, 520, 1380), *BODY), z=120))
    parts.append(s3d.at(s3d.material(s3d.box("front_panel_trim", 760, 20, 630), *TRIM), y=-266, z=240))
    parts.append(s3d.at(s3d.material(s3d.box("dial_bezel", 740, 28, 300), *CHROME), y=-270, z=1080))
    parts.append(s3d.at(s3d.material(s3d.box("meter_glow", 680, 14, 240), *GLOW), y=-274, z=1110))
    parts.append(s3d.at(s3d.material(s3d.box("nozzle_holster", 68, 120, 260), *CHROME), x=440, z=780))
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("fuel_hose", 42, 960), *RUBBER), x=472, y=-20, z=220))
    with s3d.facets(12):
        parts.append(s3d.at(s3d.material(s3d.cylinder("globe_neck", 160, 80), *CHROME), z=1500))
        parts.append(s3d.at(s3d.material(s3d.sphere("brand_globe", 340), *GLOW), z=1570))
    return s3d.assembly("gas_pump_poseidon_island", *parts)
