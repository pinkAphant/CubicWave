"""Angled dual-coil Qi wireless phone charger stand with lip and status LED (90x110x135 mm)."""
import sand3d as s3d

BLACK = ("plastic", "#23262C")
FABRIC = ("fabric", "#3C4048")
ALU = ("aluminium", "#C4CAD0")
LED = ("light", "#42B8FF")


def build():
    parts = [
        s3d.chamfer(s3d.material(s3d.box("stand_foot", 86, 106, 14), *BLACK), 3),
        s3d.at(s3d.chamfer(s3d.material(s3d.box("stand_neck", 46, 22, 58), *ALU), 3), y=20, z=14, rx=-15),
        s3d.at(s3d.chamfer(s3d.material(s3d.box("coil_plate", 78, 12, 124), *FABRIC), 3), y=4, z=22, rx=-22),
        s3d.at(s3d.chamfer(s3d.material(s3d.box("phone_lip", 78, 22, 12), *BLACK), 2), y=-22, z=18, rx=-22),
        s3d.at(s3d.material(s3d.box("status_led", 16, 4, 4), *LED), y=-52, z=5),
    ]
    return s3d.assembly("nightstand_qi_charger_stand", *parts)
