"""Rooftop industrial galvanized HVAC chiller with twin fan shrouds."""
import sand3d as s3d

GALV = ("brushed_steel", "#9AA2A8")
IRON = ("steel", "#363A40")
DARK = ("painted_metal", "#23262A")


def build():
    parts = []
    # Skid base frame at z=0
    for sx in (-520, 520):
        for sy in (-520, 520):
            parts.append(s3d.at(s3d.material(s3d.box(f"skid_{sx}_{sy}", 90, 90, 120), *IRON), x=sx, y=sy, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("skid_deck", 1150, 1200, 40), *IRON), z=120))

    # Main galvanized chiller cabinet (z=160..1280)
    parts.append(s3d.at(s3d.material(s3d.box("chiller_cabinet", 1100, 1150, 1120), *GALV), z=160))
    # Louvered coil grilles on front (-Y) and back (+Y)
    for sy in (-585, 585):
        for lz in range(260, 1120, 140):
            parts.append(s3d.at(s3d.material(s3d.box(f"louver_{sy}_{lz}", 960, 24, 48), *DARK), y=sy, z=lz))

    # Twin top fan shrouds with 8-facet rings and blades
    with s3d.facets(8):
        for fx in (-280, 280):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"fan_shroud_{fx}", 480, 180), *IRON), x=fx, z=1280))
            parts.append(s3d.at(s3d.material(s3d.torus(f"fan_ring_{fx}", 420, 36), *DARK), x=fx, z=1440))
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"fan_hub_{fx}", 120, 60), *IRON), x=fx, z=1420))
            for ang in (0, 90):
                parts.append(s3d.at(s3d.material(s3d.box(f"fan_blade_{fx}_{ang}", 380, 44, 16), *DARK), x=fx, z=1440, rz=ang))

    return s3d.assembly("roof_galv_hvac_chiller", *parts)
