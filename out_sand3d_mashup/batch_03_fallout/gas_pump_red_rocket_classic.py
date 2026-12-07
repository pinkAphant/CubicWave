"""Classic Red Rocket domed chrome coolant and fusion fuel pump (740x560x1960mm)."""
import sand3d as s3d

BODY = ("painted_metal", "#C42824")
TRIM = ("painted_metal", "#ECE6D4")
CHROME = ("chrome", "#CFD6DC")
GLASS = ("glass", "#DCF2F6")
GLOW = ("light", "#FFE48A")
RUBBER = ("rubber", "#1E2024")


def build():
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box("island_plinth", 740, 560, 120), *CHROME), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("pump_cabinet", 660, 480, 1420), *BODY), z=120))
    parts.append(s3d.at(s3d.material(s3d.box("front_panel_trim", 580, 20, 646), *TRIM), y=-246, z=240))
    parts.append(s3d.at(s3d.material(s3d.box("dial_bezel", 560, 28, 300), *CHROME), y=-250, z=1120))
    parts.append(s3d.at(s3d.material(s3d.box("meter_glow", 500, 14, 240), *GLOW), y=-254, z=1150))
    parts.append(s3d.at(s3d.material(s3d.box("nozzle_holster", 68, 120, 260), *CHROME), x=350, z=800))
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("fuel_hose", 42, 985), *RUBBER), x=382, y=-20, z=220))
    with s3d.facets(12):
        parts.append(s3d.at(s3d.material(s3d.dome("rocket_dome", 500, 240), *BODY), z=1540))
        parts.append(s3d.at(s3d.material(s3d.cone("rocket_spire", 120, 200, d2=16), *CHROME), z=1760))
    parts.append(s3d.at(s3d.material(s3d.wedge("fin_l", 40, 220, 280, top=40), *TRIM), x=-330, z=1440))
    parts.append(s3d.at(s3d.material(s3d.wedge("fin_r", 40, 220, 280, top=40), *TRIM), x=330, z=1440))
    return s3d.assembly("gas_pump_red_rocket_classic", *parts)
