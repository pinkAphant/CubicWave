"""Wasteland perimeter Tesla defense pylon with copper coils and arc crown."""
import sand3d as s3d

CONCRETE = ("concrete", "#8D8C87")
STEEL = ("steel", "#484C52")
COPPER = ("copper", "#C67B48")
CERAMIC = ("ceramic", "#D8D2C4")
BRUSHED = ("brushed_steel", "#969CA2")


def build():
    parts = []
    # Concrete base block (620 x 620 x 240 at z=0)
    base = s3d.at(s3d.material(s3d.box("pylon_base", 620, 620, 240), *CONCRETE), z=0)
    parts.append(base)

    # Central steel lattice post (z=240..1720)
    with s3d.facets(16):
        post = s3d.at(s3d.material(s3d.cylinder("pylon_post", 180, 1480), *STEEL), z=240)
        parts.append(post)

        # Copper transformer coils wrapped around post
        for i, cz in enumerate((480, 820, 1160)):
            coil = s3d.at(s3d.material(s3d.cylinder(f"pylon_coil_{i}", 280, 140), *COPPER), z=cz)
            parts.append(coil)

        # Ceramic insulator collar
        insulator = s3d.at(s3d.material(s3d.cylinder("pylon_insulator", 240, 120), *CERAMIC), z=1720)
        parts.append(insulator)

    # Spiked brushed_steel arc crown (z=1840..2150)
    crown_ring = s3d.at(s3d.material(s3d.box("arc_crown_ring", 320, 320, 40), *BRUSHED), z=1840)
    parts.append(crown_ring)
    with s3d.facets(8):
        for i, (sx, sy) in enumerate(((-120, -120), (120, -120), (-120, 120), (120, 120))):
            spike = s3d.at(s3d.material(s3d.cone(f"arc_spike_{i}", 60, 270, d2=12), *BRUSHED), x=sx, y=sy, z=1880)
            parts.append(spike)

    return s3d.assembly("scrap_tesla_pylon_post", *parts)
