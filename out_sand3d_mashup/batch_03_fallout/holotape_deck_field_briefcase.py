"""Portable olive-drab military field holotape recorder (480x360x260mm)."""
import sand3d as s3d

BODY = ("painted_metal", "#4A563E")
TRIM = ("painted_metal", "#8A8268")
STEEL = ("steel", "#262A2E")
CHROME = ("chrome", "#CFD6DC")
GLOW = ("light", "#FFB836")
GLASS = ("glass", "#DCEEF2")


def build():
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box("chassis_base", 480, 360, 117), *BODY), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("reel_deck_plate", 456, 336, 143), *TRIM), z=117))
    with s3d.facets(12):
        parts.append(s3d.at(s3d.material(s3d.cylinder("tape_reel_l", 163, 44), *CHROME), x=-115, y=20, z=246))
        parts.append(s3d.at(s3d.material(s3d.cylinder("tape_reel_r", 163, 44), *CHROME), x=115, y=20, z=246))
    parts.append(s3d.at(s3d.material(s3d.box("vu_meter", 211, 18, 56), *GLOW), y=-184, z=57))
    return s3d.assembly("holotape_deck_field_briefcase", *parts)
