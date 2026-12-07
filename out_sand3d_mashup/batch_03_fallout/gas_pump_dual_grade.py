"""Dual-grade fusion and coolant wide service-station kiosk (1120x620x1880mm)."""
import sand3d as s3d

BODY = ("painted_metal", "#B82626")
TRIM = ("painted_metal", "#2A5888")
CHROME = ("chrome", "#CFD6DC")
GLASS = ("glass", "#DCF2F6")
GLOW = ("light", "#62EAFF")
RUBBER = ("rubber", "#1E2024")


def build():
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box("island_plinth", 1120, 620, 120), *CHROME), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("pump_cabinet", 1040, 540, 1540), *BODY), z=120))
    parts.append(s3d.at(s3d.material(s3d.box("front_panel_trim", 960, 20, 697), *TRIM), y=-276, z=240))
    parts.append(s3d.at(s3d.material(s3d.box("dial_bezel", 940, 28, 300), *CHROME), y=-280, z=1240))
    parts.append(s3d.at(s3d.material(s3d.box("meter_glow", 880, 14, 240), *GLOW), y=-284, z=1270))
    parts.append(s3d.at(s3d.material(s3d.box("nozzle_holster", 68, 120, 260), *CHROME), x=540, z=863))
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("fuel_hose", 42, 1062), *RUBBER), x=572, y=-20, z=220))
    parts.append(s3d.at(s3d.material(s3d.box("top_cap", 1080, 580, 140), *TRIM), z=1660))
    parts.append(s3d.at(s3d.material(s3d.box("top_sign_glow", 980, 20, 84), *GLOW), y=-296, z=1688))
    return s3d.assembly("gas_pump_dual_grade", *parts)
