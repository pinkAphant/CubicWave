"""Twin-drive armored security-log holotape cabinet (840x580x1620mm)."""
import sand3d as s3d

BODY = ("painted_metal", "#464C52")
TRIM = ("painted_metal", "#B8422A")
STEEL = ("steel", "#262A2E")
CHROME = ("chrome", "#CFD6DC")
GLOW = ("light", "#FF9A2E")
GLASS = ("glass", "#DCEEF2")


def build():
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box("rack_plinth", 840, 580, 80), *STEEL), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("rack_cabinet", 824, 564, 1540), *BODY), z=80))
    parts.append(s3d.at(s3d.material(s3d.box("tape_bay_glass", 730, 16, 560), *GLASS), y=-288, z=940))
    with s3d.facets(12):
        parts.append(s3d.at(s3d.material(s3d.cylinder("reel_l", 230, 48), *CHROME), x=-140, y=-246, z=1240, rx=90))
        parts.append(s3d.at(s3d.material(s3d.cylinder("reel_r", 230, 48), *CHROME), x=140, y=-246, z=1240, rx=90))
    parts.append(s3d.at(s3d.material(s3d.box("status_bank", 700, 20, 120), *GLOW), y=-292, z=760))
    parts.append(s3d.at(s3d.material(s3d.box("control_strip", 740, 44, 180), *TRIM), y=-302, z=540))
    return s3d.assembly("holotape_deck_security_twin", *parts)
