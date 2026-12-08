"""Wasteland perimeter Tesla defense pylon with copper coils and arc crown."""
import sand3d as s3d

CONCRETE = ("concrete", "#8D8C87")
STEEL = ("steel", "#484C52")
COPPER = ("copper", "#C67B48")
CERAMIC = ("ceramic", "#D8D2C4")
BRUSHED = ("brushed_steel", "#969CA2")


def build():
    parts = []
    # Concrete base block (620 x 620 x 220 at z=0)
    base = s3d.at(s3d.material(s3d.box("pylon_base", 620, 620, 220), *CONCRETE), z=0)
    parts.append(base)

    # Central steel lattice post (z=220..1720)
    with s3d.facets(16):
        post = s3d.at(s3d.material(s3d.cylinder("pylon_post", 140, 1500), *STEEL), z=220)
        parts.append(post)

    # Copper transformer coils wrapped around post
    with s3d.facets(16):
        for i in range(4):
            coil = s3d.at(s3d.material(s3d.cylinder(f"pylon_coil_{i}", 260, 60), *COPPER), z=420 + i * 220)
            parts.append(coil)

    # Ceramic insulator collar
    insulator = s3d.at(s3d.material(s3d.cylinder("pylon_insulator", 220, 120), *CERAMIC), z=1720)
    parts.append(insulator)

    # Spiked brushed_steel arc crown (z=1840..2150)
    with s3d.facets(16):
        crown_ring = s3d.at(s3d.material(s3d.cylinder("pylon_crown_ring", 320, 40), *BRUSHED), z=1840)
        parts.append(crown_ring)
        for i in range(4):
            spike = s3d.at(
                s3d.material(s3d.cone(f"pylon_spike_{i}", 44, 270, d2=10), *BRUSHED),
                x=0 if i == 0 else (140 if i == 1 else -140),
                y=0 if i == 2 else (140 if i == 3 else -140),
                z=1880,
            )
            parts.append(spike)

    return s3d.assembly("scrap_tesla_pylon_post", *parts)
