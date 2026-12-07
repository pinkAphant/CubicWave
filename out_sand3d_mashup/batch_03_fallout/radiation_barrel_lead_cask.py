"""Ribbed-steel lead-lined heavy isotope containment cask (780x780x1180mm)."""
import sand3d as s3d

DRUM = ("painted_metal", "#4E555C")
BAND = ("painted_metal", "#D6A828")
STEEL = ("steel", "#34383E")
WOOD = ("pine", "#8A6C48")
GLOW = ("light", "#48F0FF")


def build():
    parts = []
    with s3d.facets(14):
        parts.append(s3d.at(s3d.material(s3d.cylinder("cask_base", 760, 100), *STEEL), z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("cask_core", 640, 960), *DRUM), z=100))
        parts.append(s3d.at(s3d.material(s3d.cylinder("cooling_fin_220", 740, 44), *BAND), z=220))
        parts.append(s3d.at(s3d.material(s3d.cylinder("cooling_fin_420", 740, 44), *BAND), z=420))
        parts.append(s3d.at(s3d.material(s3d.cylinder("cooling_fin_620", 740, 44), *BAND), z=620))
        parts.append(s3d.at(s3d.material(s3d.cylinder("cooling_fin_820", 740, 44), *BAND), z=820))
        parts.append(s3d.at(s3d.material(s3d.cylinder("top_flange", 760, 120), *STEEL), z=1060))
        parts.append(s3d.at(s3d.material(s3d.cylinder("status_ring", 680, 40), *GLOW), z=1020))
    return s3d.assembly("radiation_barrel_lead_cask", *parts)
