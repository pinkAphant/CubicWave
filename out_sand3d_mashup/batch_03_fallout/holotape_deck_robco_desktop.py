"""Compact RobCo desktop dual-spool holotape reader (540x380x420mm)."""
import sand3d as s3d

BODY = ("painted_metal", "#5E6B58")
TRIM = ("painted_metal", "#2B302C")
STEEL = ("steel", "#262A2E")
CHROME = ("chrome", "#CFD6DC")
GLOW = ("light", "#3CFF6B")
GLASS = ("glass", "#DCEEF2")


def build():
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box("chassis_base", 540, 380, 189), *BODY), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("reel_deck_plate", 516, 356, 231), *TRIM), z=189))
    with s3d.facets(12):
        parts.append(s3d.at(s3d.material(s3d.cylinder("tape_reel_l", 183, 44), *CHROME), x=-129, y=20, z=406))
        parts.append(s3d.at(s3d.material(s3d.cylinder("tape_reel_r", 183, 44), *CHROME), x=129, y=20, z=406))
    parts.append(s3d.at(s3d.material(s3d.box("vu_meter", 237, 18, 56), *GLOW), y=-194, z=92))
    return s3d.assembly("holotape_deck_robco_desktop", *parts)
