"""Rooftop industrial military_od antenna mast seated at z=0."""
import sand3d as s3d

OLIVE = ("painted_metal", "#4E5D3C")
GUNMETAL = ("steel", "#3A3F45")
STEEL = ("brushed_steel", "#7A828A")


def build():
    parts = []
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("base_plate", 800, 60), *GUNMETAL), z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("mast_pole", 120, 2340), *GUNMETAL), z=60))
        for dz in (1200, 1700, 2100):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"dish_drum_{dz}", 420, 120), *OLIVE), z=dz))
    return s3d.assembly("roof_mil_antenna_mast", *parts)
