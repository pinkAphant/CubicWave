"""Four-tier white fondant wedding cake with cascading sugar roses and brass ring topper."""
import sand3d as s3d

CHROME = ("chrome", "#D0D8E0")
CERAMIC = ("ceramic", "#F6F2EC")
ROSE = ("fabric", "#E85A78")
BRASS = ("brass", "#D6A83A")


def build():
    parts = []
    with s3d.facets(12):
        # Footed chrome plateau seated at z=0
        foot = s3d.at(s3d.material(s3d.cylinder("cake_stand_foot", 220, 24), *CHROME), z=0)
        stem = s3d.at(s3d.material(s3d.cylinder("cake_stand_stem", 64, 120), *CHROME), z=24)
        plate = s3d.at(s3d.material(s3d.cylinder("cake_stand_plate", 480, 24), *CHROME), z=144)
        parts.extend([foot, stem, plate])

        # Four stepped ceramic cake tiers (z=168..690)
        tiers = [
            (420, 150, 168),
            (330, 140, 318),
            (240, 130, 458),
            (160, 120, 588),
        ]
        for i, (d, h, z0) in enumerate(tiers):
            tier = s3d.at(s3d.material(s3d.cylinder(f"cake_tier_{i}", d, h), *CERAMIC), z=z0)
            parts.append(tier)

        # Cascading sugar roses along the side of the cake
        with s3d.facets(6):
            for i in range(6):
                rx = -140 + i * 48
                ry = -160 + i * 22
                rz = 220 + i * 68
                rose = s3d.at(s3d.material(s3d.sphere(f"sugar_rose_{i}", 44), *ROSE), x=rx, y=ry, z=rz)
                parts.append(rose)

        # Brass ring topper at z=708..740
        topper = s3d.at(s3d.material(s3d.torus("brass_ring_topper", 44, 12), *BRASS), z=708)
        parts.append(topper)

    return s3d.assembly("sd_wedding_cake_four_tier_fondant_roses", *parts)
