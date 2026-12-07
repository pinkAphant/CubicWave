"""Wheeled laboratory diagnostic data-tape reader cart (760x540x1440mm)."""
import sand3d as s3d

BODY = ("painted_metal", "#C8C6BC")
TRIM = ("painted_metal", "#385A6C")
STEEL = ("steel", "#262A2E")
CHROME = ("chrome", "#CFD6DC")
GLOW = ("light", "#52FF9A")
GLASS = ("glass", "#DCEEF2")


def build():
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box("pedestal_base", 760, 540, 80), *STEEL), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("lower_bay", 730, 510, 748), *BODY), z=80))
    parts.append(s3d.at(s3d.material(s3d.wedge("upper_console", 730, 510, 612, top=259), *BODY), z=828))
    with s3d.facets(12):
        parts.append(s3d.at(s3d.material(s3d.cylinder("spool_l", 210, 42), *CHROME), x=-140, y=-180, z=1094, rx=74))
        parts.append(s3d.at(s3d.material(s3d.cylinder("spool_r", 210, 42), *CHROME), x=140, y=-180, z=1094, rx=74))
    parts.append(s3d.at(s3d.material(s3d.box("readout_bar", 486, 24, 90), *GLOW), y=-266, z=806))
    return s3d.assembly("holotape_deck_rolling_cart", *parts)
