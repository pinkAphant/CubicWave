"""Galaxy News Radio slanted broadcast studio tape deck (780x600x1320mm)."""
import sand3d as s3d

BODY = ("painted_metal", "#5B4838")
TRIM = ("painted_metal", "#D4A238")
STEEL = ("steel", "#262A2E")
CHROME = ("chrome", "#CFD6DC")
GLOW = ("light", "#FFE268")
GLASS = ("glass", "#DCEEF2")


def build():
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box("pedestal_base", 780, 600, 80), *STEEL), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("lower_bay", 750, 570, 686), *BODY), z=80))
    parts.append(s3d.at(s3d.material(s3d.wedge("upper_console", 750, 570, 554, top=288), *BODY), z=766))
    with s3d.facets(12):
        parts.append(s3d.at(s3d.material(s3d.cylinder("spool_l", 210, 42), *CHROME), x=-140, y=-210, z=1003, rx=74))
        parts.append(s3d.at(s3d.material(s3d.cylinder("spool_r", 210, 42), *CHROME), x=140, y=-210, z=1003, rx=74))
    parts.append(s3d.at(s3d.material(s3d.box("readout_bar", 499, 24, 90), *GLOW), y=-296, z=739))
    return s3d.assembly("holotape_deck_broadcast_slant", *parts)
