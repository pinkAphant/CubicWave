"""Rooftop industrial military_od exhaust hood duct seated at z=0: olive drab (#4e5d3c) and gunmetal (#3a3f45) commercial kitchen rooftop exhaust fan mushroom hood with elbow duct. Use `s3d.facets(8)` for curved solids and keep all parts grounded cleanly at z=0."""
import sand3d as s3d

OLIVE = ("painted_metal", "#4E5D3C")
GUNMETAL = ("steel", "#3A3F45")
DARK = ("steel", "#22252A")


def build():
    parts = []
    with s3d.facets(8):
        parts.append(s3d.material(s3d.cylinder("duct_pipe", 340, 1080), *GUNMETAL))
        parts.append(s3d.at(s3d.material(s3d.cylinder("hood_skirt", 1100, 140), *OLIVE), z=1080))
        parts.append(s3d.at(s3d.material(s3d.cone("hood_cone", 1100, 180, d2=360), *GUNMETAL), z=1220))
    parts.append(s3d.at(s3d.material(s3d.box("support_leg_l", 60, 60, 1080), *DARK), x=-420, y=220))
    parts.append(s3d.at(s3d.material(s3d.box("support_leg_r", 60, 60, 1080), *DARK), x=420, y=220))
    return s3d.assembly("roof_mil_exhaust_hood_duct", *parts)
