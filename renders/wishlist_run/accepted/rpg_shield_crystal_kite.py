"""Elven Crystal Kite Shield 560x140x860 mm seated at z=0: faceted translucent glass kite body framed in chrome filigree ribs with glowing center gem."""
import sand3d as s3d

GLASS = ("glass", "#78d8ff")
CHROME = ("chrome", "#d8e2ea")
GEM = ("light", "#58e8ff")


def build():
    parts = []
    # Translucent glass kite body (560 wide x 40 thick x 860 tall, pointed top)
    body = s3d.extrude("kite_body", s3d.poly([
        (0, 430), (280, 120), (200, -180), (0, -430), (-200, -180), (-280, 120),
    ]), 40)
    body = s3d.at(body, rx=90, y=20)
    parts.append(s3d.material(body, *GLASS))

    # Chrome filigree ribs radiating from the center gem
    for i, (rx, rz, ln) in enumerate(((0, 0, 560), (-140, -60, 420), (140, -60, 420), (-90, 120, 300), (90, 120, 300))):
        rib = s3d.box("filigree_rib_%d" % i, 24, 24, ln)
        rib = s3d.at(rib, rx=90, x=rx, y=-28, z=rz - ln // 2)
        parts.append(s3d.material(rib, *CHROME))

    # Glowing center gem
    with s3d.facets(8):
        gem = s3d.sphere("center_gem", 120)
        gem = s3d.at(gem, y=-40, z=430)
        parts.append(s3d.material(gem, *GEM))

    return s3d.assembly("rpg_shield_crystal_kite", *parts)
