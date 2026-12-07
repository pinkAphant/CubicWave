"""Tall 19-inch rack-mounted mainframe data-tape bank (680x620x1880mm)."""
import sand3d as s3d

BODY = ("painted_metal", "#3C444C")
TRIM = ("painted_metal", "#C8A032")
STEEL = ("steel", "#262A2E")
CHROME = ("chrome", "#CFD6DC")
GLOW = ("light", "#46E8FF")
GLASS = ("glass", "#DCEEF2")


def build():
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box("rack_plinth", 680, 620, 80), *STEEL), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("rack_cabinet", 664, 604, 1800), *BODY), z=80))
    parts.append(s3d.at(s3d.material(s3d.box("tape_bay_glass", 570, 16, 560), *GLASS), y=-308, z=1200))
    with s3d.facets(12):
        parts.append(s3d.at(s3d.material(s3d.cylinder("reel_l", 230, 48), *CHROME), x=-140, y=-266, z=1500, rx=90))
        parts.append(s3d.at(s3d.material(s3d.cylinder("reel_r", 230, 48), *CHROME), x=140, y=-266, z=1500, rx=90))
    parts.append(s3d.at(s3d.material(s3d.box("status_bank", 540, 20, 120), *GLOW), y=-312, z=1020))
    parts.append(s3d.at(s3d.material(s3d.box("control_strip", 580, 44, 180), *TRIM), y=-322, z=800))
    return s3d.assembly("holotape_deck_rack_bank", *parts)
