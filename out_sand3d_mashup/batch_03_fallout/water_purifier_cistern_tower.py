"""Elevated steel-frame settlement water cistern and filter tower (1880x1880x2860mm)."""
import sand3d as s3d

MAIN = ("painted_metal", "#5A6468")
TRIM = ("painted_metal", "#C8982C")
STEEL = ("steel", "#2E3238")
GLASS = ("glass", "#D8F4FA")
WATER = ("light", "#48E2FF")
COPPER = ("copper", "#B86E3C")


def build():
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box("leg_-780_-780", 120, 120, 1372), *STEEL), x=-780, y=-780, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("leg_-780_780", 120, 120, 1372), *STEEL), x=-780, y=780, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("leg_780_-780", 120, 120, 1372), *STEEL), x=780, y=-780, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("leg_780_780", 120, 120, 1372), *STEEL), x=780, y=780, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("platform_deck", 1880, 1880, 96), *STEEL), z=1372))
    with s3d.facets(14):
        parts.append(s3d.at(s3d.material(s3d.cylinder("cistern_tank", 1466, 1148), *MAIN), z=1468))
        parts.append(s3d.at(s3d.material(s3d.cone("cistern_roof", 1579, 244, d2=80), *TRIM), z=2616))
        parts.append(s3d.at(s3d.material(s3d.cylinder("outlet_pipe", 110, 1372), *WATER), z=0))
    return s3d.assembly("water_purifier_cistern_tower", *parts)
