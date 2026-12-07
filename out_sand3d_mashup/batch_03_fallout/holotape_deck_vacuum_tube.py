"""Glowing vacuum-tube hi-fi wasteland holotape deck (620x420x520mm)."""
import sand3d as s3d

BODY = ("painted_metal", "#6E4A36")
TRIM = ("painted_metal", "#C88A38")
STEEL = ("steel", "#262A2E")
CHROME = ("chrome", "#CFD6DC")
GLOW = ("light", "#FF8C36")
GLASS = ("glass", "#DCEEF2")


def build():
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box("chassis_base", 620, 420, 234), *BODY), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("reel_deck_plate", 596, 396, 286), *TRIM), z=234))
    with s3d.facets(12):
        parts.append(s3d.at(s3d.material(s3d.cylinder("tape_reel_l", 210, 44), *CHROME), x=-148, y=20, z=506))
        parts.append(s3d.at(s3d.material(s3d.cylinder("tape_reel_r", 210, 44), *CHROME), x=148, y=20, z=506))
    parts.append(s3d.at(s3d.material(s3d.box("vu_meter", 272, 18, 56), *GLOW), y=-214, z=114))
    return s3d.assembly("holotape_deck_vacuum_tube", *parts)
