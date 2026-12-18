"""Gag arrow-through-the-head headband with oak fletching and chrome tip."""
import sand3d as s3d

HOOP = ("plastic", "#2C3038")
OAK = ("oak", "#9A6E40")
CHROME = ("chrome", "#CFD5DC")


def build():
    parts = []
    # Curved headband hoop seated at z=0 (165 x 185 footprint)
    parts.append(s3d.at(s3d.material(s3d.box("hoop_front", 165, 14, 14), *HOOP), y=-85, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("hoop_back", 165, 14, 14), *HOOP), y=85, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("hoop_left", 14, 157, 14), *HOOP), x=-75, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("hoop_right", 14, 157, 14), *HOOP), x=75, z=0))

    # Left oak feathered fletching shaft + vanes (z=14..92)
    parts.append(s3d.at(s3d.material(s3d.box("fletching_shaft", 16, 16, 78), *OAK), x=-68, z=14))
    parts.append(s3d.at(s3d.material(s3d.box("fletching_vane", 24, 10, 56), *OAK), x=-68, z=30))

    # Right chrome broadhead arrow tip
    parts.append(s3d.at(s3d.material(s3d.box("chrome_shaft", 16, 16, 48), *CHROME), x=68, z=14))
    parts.append(s3d.at(s3d.material(s3d.wedge("chrome_broadhead", 28, 28, 30), *CHROME), x=68, z=62))

    return s3d.assembly("prank_arrow_headband", *parts)
