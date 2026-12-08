"""Countertop water-flosser irrigator with 600 ml reservoir, pump base, and jet wand."""
import sand3d as s3d

WATER = ("water", "#4AB8E8")
PLASTIC = ("plastic", "#F0F2F5")
DARK = ("plastic", "#2A2E34")


def build():
    parts = []
    with s3d.facets(12):
        # Pump base (110 x 96 x 118)
        base = s3d.at(s3d.material(s3d.box("pump_base", 110, 96, 118), *PLASTIC), x=0, y=0, z=0)
        parts.append(base)

        # Translucent 600 ml reservoir tank (104 x 92 x 107) seated on base at z=118
        tank = s3d.at(s3d.material(s3d.box("reservoir_tank", 104, 92, 107), *WATER), x=0, y=0, z=118)
        parts.append(tank)

        # Pressure dial on front (-Y)
        dial = s3d.at(s3d.material(s3d.cylinder("pressure_dial", 28, 14), *DARK), x=0, y=-48, z=68, rx=90)
        parts.append(dial)

        # Docked curved jet wand on +X side (total X = 135 mm)
        wand = s3d.at(s3d.material(s3d.box("jet_wand", 22, 22, 180), *PLASTIC), x=62, y=0, z=20)
        wand_tip = s3d.at(s3d.material(s3d.box("jet_wand_tip", 18, 18, 25), *DARK), x=62, y=0, z=200)
        parts.extend([wand, wand_tip])

    return s3d.assembly("water_flosser_countertop", *parts)
