"""Countertop stainless-steel nacho cheese pump dispenser beside a chip tray."""
import sand3d as s3d

STEEL = ("brushed_steel", "#D0D6DC")
CHROME = ("chrome", "#DCE2E8")
CHEESE = ("plastic", "#FFCA3A")
CHIP = ("plastic", "#F4B942")

W, D, H = 260, 280, 340


def build():
    parts = []
    with s3d.facets(12):
        # Chip tray at front (y=-85)
        tray_outer = s3d.at(s3d.material(s3d.box("chip_tray", 240, 110, 36), *STEEL), y=-85, z=0)
        tray_cut = s3d.at(s3d.box("chip_tray_cut", 220, 90, 28), y=-85, z=10)
        parts.append(s3d.cut(tray_outer, tray_cut))

        # Heated cylindrical dispenser body at rear (y=+55)
        body = s3d.at(s3d.material(s3d.cylinder("dispenser_body", 150, 240), *STEEL), y=55, z=0)
        # Glowing cheese nozzle spout at front of body
        nozzle = s3d.at(s3d.material(s3d.cylinder("cheese_nozzle", 44, 56), *CHEESE), y=-25, z=120)
        # Chrome lever pump on top
        pump_base = s3d.at(s3d.material(s3d.cylinder("pump_collar", 64, 24), *CHROME), y=55, z=240)
        pump_stem = s3d.at(s3d.material(s3d.cylinder("pump_stem", 24, 56), *CHROME), y=55, z=264)
        pump_lever = s3d.at(s3d.material(s3d.box("pump_lever", 24, 72, 20), *CHROME), y=30, z=320)
        parts.extend([body, nozzle, pump_base, pump_stem, pump_lever])

    # Tortilla chip triangles resting in tray (z=10..22)
    for i, (cx, cy, rz) in enumerate(((-65, -95, 15), (0, -75, -20), (65, -95, 35))):
        chip = s3d.material(s3d.wedge(f"tortilla_chip_{i}", 64, 56, 12, top=0), *CHIP)
        parts.append(s3d.at(chip, x=cx, y=cy, z=10, rz=rz))

    return s3d.assembly("food_nachos_cheese_dispenser", *parts)
