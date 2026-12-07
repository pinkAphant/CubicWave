"""Dented tilted hazard drum with glowing radioactive puddle (1120x960x760mm)."""
import sand3d as s3d

DRUM = ("painted_metal", "#C89824")
BAND = ("painted_metal", "#242628")
STEEL = ("steel", "#34383E")
WOOD = ("pine", "#8A6C48")
GLOW = ("light", "#64FF36")


def build():
    parts = []
    with s3d.facets(14):
        parts.append(s3d.at(s3d.material(s3d.cylinder("rad_puddle", 920, 16), *GLOW), x=120, z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("fallen_drum", 560, 880), *DRUM), x=-380, z=300, ry=82))
        parts.append(s3d.at(s3d.material(s3d.cylinder("drum_band", 574, 140), *BAND), x=-20, z=350, ry=82))
    return s3d.assembly("radiation_barrel_tilted_leak", *parts)
