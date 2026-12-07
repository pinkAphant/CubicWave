"""Bolted-flange high-security plutonium storage canister (520x520x1040mm)."""
import sand3d as s3d

DRUM = ("painted_metal", "#32383E")
BAND = ("painted_metal", "#C83828")
STEEL = ("steel", "#34383E")
WOOD = ("pine", "#8A6C48")
GLOW = ("light", "#38E8FF")


def build():
    parts = []
    with s3d.facets(14):
        parts.append(s3d.at(s3d.material(s3d.cylinder("cask_base", 500, 100), *STEEL), z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("cask_core", 380, 820), *DRUM), z=100))
        parts.append(s3d.at(s3d.material(s3d.cylinder("cooling_fin_220", 480, 44), *BAND), z=220))
        parts.append(s3d.at(s3d.material(s3d.cylinder("cooling_fin_420", 480, 44), *BAND), z=420))
        parts.append(s3d.at(s3d.material(s3d.cylinder("cooling_fin_620", 480, 44), *BAND), z=620))
        parts.append(s3d.at(s3d.material(s3d.cylinder("cooling_fin_820", 480, 44), *BAND), z=820))
        parts.append(s3d.at(s3d.material(s3d.cylinder("top_flange", 500, 120), *STEEL), z=920))
        parts.append(s3d.at(s3d.material(s3d.cylinder("status_ring", 420, 40), *GLOW), z=880))
    return s3d.assembly("radiation_barrel_plutonium_can", *parts)
