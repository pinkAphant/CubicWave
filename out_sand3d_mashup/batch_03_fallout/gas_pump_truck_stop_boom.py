"""Tall overhead-boom highway truck-stop fusion pump (960x640x2320mm)."""
import sand3d as s3d

BODY = ("painted_metal", "#385278")
TRIM = ("painted_metal", "#E0B432")
CHROME = ("chrome", "#CFD6DC")
GLASS = ("glass", "#DCF2F6")
GLOW = ("light", "#FFE278")
RUBBER = ("rubber", "#1E2024")


def build():
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box("island_plinth", 960, 640, 120), *CHROME), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("pump_cabinet", 880, 560, 1780), *BODY), z=120))
    parts.append(s3d.at(s3d.material(s3d.box("front_panel_trim", 800, 20, 798), *TRIM), y=-286, z=240))
    parts.append(s3d.at(s3d.material(s3d.box("dial_bezel", 780, 28, 300), *CHROME), y=-290, z=1480))
    parts.append(s3d.at(s3d.material(s3d.box("meter_glow", 720, 14, 240), *GLOW), y=-294, z=1510))
    parts.append(s3d.at(s3d.material(s3d.box("nozzle_holster", 68, 120, 260), *CHROME), x=460, z=988))
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("fuel_hose", 42, 1216), *RUBBER), x=492, y=-20, z=220))
    parts.append(s3d.at(s3d.material(s3d.box("boom_mast", 110, 110, 420), *CHROME), x=340, z=1900))
    parts.append(s3d.at(s3d.material(s3d.box("boom_arm", 620, 84, 84), *TRIM), x=600, z=2240))
    return s3d.assembly("gas_pump_truck_stop_boom", *parts)
