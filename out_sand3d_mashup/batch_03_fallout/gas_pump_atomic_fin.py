"""Atomic-fin rocket-top retro highway fuel dispenser (780x580x2080mm)."""
import sand3d as s3d

BODY = ("painted_metal", "#248292")
TRIM = ("painted_metal", "#E8E2D2")
CHROME = ("chrome", "#CFD6DC")
GLASS = ("glass", "#DCF2F6")
GLOW = ("light", "#52F0FF")
RUBBER = ("rubber", "#1E2024")


def build():
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box("island_plinth", 780, 580, 120), *CHROME), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("pump_cabinet", 700, 500, 1540), *BODY), z=120))
    parts.append(s3d.at(s3d.material(s3d.box("front_panel_trim", 620, 20, 697), *TRIM), y=-256, z=240))
    parts.append(s3d.at(s3d.material(s3d.box("dial_bezel", 600, 28, 300), *CHROME), y=-260, z=1240))
    parts.append(s3d.at(s3d.material(s3d.box("meter_glow", 540, 14, 240), *GLOW), y=-264, z=1270))
    parts.append(s3d.at(s3d.material(s3d.box("nozzle_holster", 68, 120, 260), *CHROME), x=370, z=863))
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("fuel_hose", 42, 1062), *RUBBER), x=402, y=-20, z=220))
    with s3d.facets(12):
        parts.append(s3d.at(s3d.material(s3d.dome("rocket_dome", 520, 240), *BODY), z=1660))
        parts.append(s3d.at(s3d.material(s3d.cone("rocket_spire", 120, 200, d2=16), *CHROME), z=1880))
    parts.append(s3d.at(s3d.material(s3d.wedge("fin_l", 40, 220, 280, top=40), *TRIM), x=-350, z=1560))
    parts.append(s3d.at(s3d.material(s3d.wedge("fin_r", 40, 220, 280, top=40), *TRIM), x=350, z=1560))
    return s3d.assembly("gas_pump_atomic_fin", *parts)
