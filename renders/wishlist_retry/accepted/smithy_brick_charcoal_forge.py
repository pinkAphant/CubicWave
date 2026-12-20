"""Brick Charcoal Forge & Chimney Hood 1280x960x1780 mm seated at z=0:
rock brick hearth base, glowing coal firepot, tapered steel exhaust hood."""
import sand3d as s3d

BRICK = ("rock", "#8c4234")
COAL = ("light", "#ff5818")
HOOD = ("steel", "#2e3238")


def build():
    parts = []
    hearth = s3d.chamfer(s3d.box("brick_hearth", 1280, 960, 760), 12)
    parts.append(s3d.material(hearth, *BRICK))
    with s3d.facets(8):
        pot = s3d.at(s3d.cylinder("coal_firepot", 420, 120), x=-180, z=760)
        parts.append(s3d.material(pot, *COAL))
        hood_low = s3d.at(s3d.cylinder("hood_low", 560, 120), x=-180, z=880)
        parts.append(s3d.material(hood_low, *HOOD))
        hood_high = s3d.at(s3d.cone("hood_high", 560, 780, d2=240), x=-180, z=1000)
        parts.append(s3d.material(hood_high, *HOOD))
    return s3d.assembly("smithy_brick_charcoal_forge", *parts)
