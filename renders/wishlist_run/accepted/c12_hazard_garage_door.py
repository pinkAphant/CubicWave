"""Rust C12 hazmat skin garage door seated at z=0: yellow and charcoal hazard-striped sectional roll-up garage door with horizontal ribs and side tracks."""
import sand3d as s3d

YELLOW = ("painted_metal", "#E5B822")
CHARCOAL = ("painted_metal", "#2A2D34")
STEEL = ("steel", "#3A3F45")


def build():
    parts = []
    # Side track channels (full height)
    for sx in (-1060, 1060):
        parts.append(s3d.material(s3d.at(s3d.box(f"track_{sx}", 80, 120, 2400), x=sx, z=0), *STEEL))
    # Sectional door panels: 6 horizontal sections, alternating yellow/charcoal hazard bands
    for i in range(6):
        z0 = i * 390
        mat = YELLOW if i % 2 == 0 else CHARCOAL
        parts.append(s3d.material(s3d.at(s3d.box(f"panel_{i}", 2040, 60, 380), z=z0 + 5), *mat))
        # Raised horizontal rib on each section
        parts.append(s3d.material(s3d.at(s3d.box(f"rib_{i}", 2040, 20, 40), y=-40, z=z0 + 170), *mat))
    # Bottom weather seal
    parts.append(s3d.material(s3d.at(s3d.box("seal", 2040, 70, 30), y=-5, z=0), *CHARCOAL))
    # Top header lintel
    parts.append(s3d.material(s3d.at(s3d.box("lintel", 2200, 140, 120), z=2280), *STEEL))
    return s3d.assembly("c12_hazard_garage_door", *parts)
