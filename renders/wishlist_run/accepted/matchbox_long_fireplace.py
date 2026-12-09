"""Extra-long painted-metal hearth matchbox with brass crest and half-pulled drawer."""
import sand3d as s3d

METAL = ("painted_metal", "#384E42")
BRASS = ("brass", "#C49C42")
STRIKE = ("painted_metal", "#242628")
WOOD = ("oak", "#9C6B3B")
MATCH = ("painted_metal", "#C83228")


def build():
    parts = []
    # Outer sleeve (280 x 64 x 34) hollowed into a drawer cavity
    sleeve = s3d.at(s3d.material(s3d.box("hearth_sleeve", 280, 64, 34), *METAL), z=0)
    cavity = s3d.at(s3d.box("drawer_cavity", 264, 52, 22), x=12, z=6)
    parts.append(s3d.cut(sleeve, cavity))

    # Half-pulled drawer tray seated inside cavity
    tray = s3d.at(s3d.material(s3d.box("drawer_tray", 256, 48, 18), *WOOD), x=16, z=6)
    parts.append(tray)

    # Striking strip on top
    parts.append(s3d.at(s3d.material(s3d.box("strike_strip", 220, 18, 10), *STRIKE), x=10, y=16, z=34))

    # Brass foil crest on top
    parts.append(s3d.at(s3d.material(s3d.box("brass_crest", 48, 24, 10), *BRASS), x=-90, z=34))

    # Miniature match sticks inside drawer
    with s3d.facets(4):
        for i in range(4):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"match_stick_{i}", 10, 120), *MATCH), x=-90, y=-12 + i * 8, z=14, ry=90))

    return s3d.assembly("matchbox_long_fireplace", *parts)
