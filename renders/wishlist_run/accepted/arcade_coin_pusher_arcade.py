"""Carnival coin-pusher arcade cabinet seated at z=0."""
import sand3d as s3d

RED = ("painted_metal", "#C43228")
GLASS = ("glass", "#D8EEF4")
BRASS = ("brass", "#E8B422")
LIGHT = ("light", "#FFAA22")
STEEL = ("steel", "#2A2E34")


def build():
    parts = []
    # Lower pedestal (740 x 820 x 760)
    parts.append(s3d.at(s3d.material(s3d.box("pedestal_base", 740, 820, 760), *RED), z=0))
    # Angled glass front showcase
    parts.append(s3d.at(s3d.material(s3d.box("showcase_glass", 700, 24, 320), *GLASS), y=-390, z=760, rx=-18))
    # Stepped brass reciprocating pusher shelf + coin pile
    parts.append(s3d.at(s3d.material(s3d.box("pusher_shelf", 680, 420, 40), *BRASS), y=-120, z=760))
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("coin_pile", 220, 60), *BRASS), x=-120, y=-140, z=800))
        parts.append(s3d.at(s3d.material(s3d.cylinder("coin_pile_2", 180, 50), *BRASS), x=140, y=-100, z=800))
    # Carnival crown marquee (z=1100..1780)
    parts.append(s3d.at(s3d.material(s3d.box("marquee_crown", 740, 220, 680), *RED), y=280, z=1100))
    parts.append(s3d.at(s3d.material(s3d.box("marquee_light", 660, 240, 180), *LIGHT), y=260, z=1600))
    return s3d.assembly("arcade_coin_pusher_arcade", *parts)
