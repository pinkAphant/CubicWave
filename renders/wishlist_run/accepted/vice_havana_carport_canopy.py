"""Sunflower and turquoise cantilevered retro carport canopy (1800x2200x2400 mm)."""
import sand3d as s3d

YELLOW = ("painted_metal", "#E8B838")
TEAL = ("painted_metal", "#2AB7CA")
STEEL = ("steel", "#343A40")


def build():
    parts = []
    # Rear steel columns and crossbeam
    for sx in (-820, 820):
        parts.append(s3d.at(s3d.material(s3d.box(f"col_{sx}", 90, 90, 2280), *STEEL), x=sx, y=1020, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("rear_beam", 1720, 100, 100), *STEEL), y=1020, z=2200))
    # Sweeping cantilevered canopy roof
    parts.append(s3d.at(s3d.material(s3d.box("canopy_yellow", 1800, 2200, 120), *YELLOW), z=2280))
    parts.append(s3d.at(s3d.material(s3d.box("canopy_teal_fascia", 1800, 60, 140), *TEAL), y=-1070, z=2240))
    return s3d.assembly("vice_havana_carport_canopy", *parts)
