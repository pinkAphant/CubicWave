"""Open-top bubbling glowing-green toxic sludge vat drum (640x640x940mm)."""
import sand3d as s3d

DRUM = ("painted_metal", "#7A4A32")
BAND = ("painted_metal", "#2A2C2E")
STEEL = ("steel", "#34383E")
WOOD = ("pine", "#8A6C48")
GLOW = ("light", "#52FF2E")


def build():
    parts = []
    with s3d.facets(14):
        parts.append(s3d.at(s3d.material(s3d.cylinder("vat_wall", 620, 920), *DRUM), z=0))
        parts.append(s3d.at(s3d.material(s3d.torus("top_lip", 624, 34), *BAND), z=890))
        parts.append(s3d.at(s3d.material(s3d.cylinder("sludge_surface", 560, 40), *GLOW), z=840))
        parts.append(s3d.at(s3d.material(s3d.sphere("bubble_1", 120), *GLOW), x=-110, y=60, z=840))
        parts.append(s3d.at(s3d.material(s3d.sphere("bubble_2", 90), *GLOW), x=120, y=-80, z=850))
    return s3d.assembly("radiation_barrel_open_sludge", *parts)
