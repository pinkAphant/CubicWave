"""Enclave black-steel encrypted holotape cipher unit (660x560x1780mm)."""
import sand3d as s3d

BODY = ("painted_metal", "#23262C")
TRIM = ("painted_metal", "#4A525C")
STEEL = ("steel", "#262A2E")
CHROME = ("chrome", "#CFD6DC")
GLOW = ("light", "#3CF0FF")
GLASS = ("glass", "#DCEEF2")


def build():
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box("rack_plinth", 660, 560, 80), *STEEL), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("rack_cabinet", 644, 544, 1700), *BODY), z=80))
    parts.append(s3d.at(s3d.material(s3d.box("tape_bay_glass", 550, 16, 560), *GLASS), y=-278, z=1100))
    with s3d.facets(12):
        parts.append(s3d.at(s3d.material(s3d.cylinder("reel_l", 230, 48), *CHROME), x=-140, y=-236, z=1400, rx=90))
        parts.append(s3d.at(s3d.material(s3d.cylinder("reel_r", 230, 48), *CHROME), x=140, y=-236, z=1400, rx=90))
    parts.append(s3d.at(s3d.material(s3d.box("status_bank", 520, 20, 120), *GLOW), y=-282, z=920))
    parts.append(s3d.at(s3d.material(s3d.box("control_strip", 560, 44, 180), *TRIM), y=-292, z=700))
    return s3d.assembly("holotape_deck_enclave_crypto", *parts)
