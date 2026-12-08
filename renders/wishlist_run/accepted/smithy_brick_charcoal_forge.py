"""Brick Charcoal Forge & Chimney Hood 1280x960x1780 mm seated at z=0: rock brick hearth, glowing coal firepot, tapered steel exhaust hood."""
import sand3d as s3d

ROCK = ("rock", "#8C4234")
COAL = ("light", "#FF5818")
STEEL = ("steel", "#2E3238")


def build():
    parts = []
    hearth = s3d.chamfer(s3d.box("brick_hearth", 1280, 960, 620), 12)
    parts.append(s3d.material(hearth, *ROCK))
    with s3d.facets(8):
        pot = s3d.at(s3d.cylinder("coal_firepot", 420, 220), x=-220, z=620)
        parts.append(s3d.material(pot, *COAL))
        hood = s3d.at(s3d.cone("exhaust_hood", 620, 940, d2=220), x=220, z=620)
        parts.append(s3d.material(hood, *STEEL))
        stack = s3d.at(s3d.cylinder("chimney_stack", 220, 220), x=220, z=1560)
        parts.append(s3d.material(stack, *STEEL))
    return s3d.assembly("smithy_brick_charcoal_forge", *parts)
