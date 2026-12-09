"""Heavy Iron Fluke Anchor 940x420x1380 mm seated at z=0: weathered steel forged anchor with curved twin flukes, oak cross-stock beam, and top mooring ring."""
import sand3d as s3d

STEEL = ("steel", "#32363E")
OAK = ("oak", "#6E482C")


def build():
    parts = []
    with s3d.facets(8):
        # Forged shank + crown hub seated at z=0
        crown = s3d.at(s3d.material(s3d.cylinder("anchor_crown_hub", 140, 120), *STEEL), z=0)
        shank = s3d.at(s3d.material(s3d.cylinder("anchor_shank", 76, 1120), *STEEL), z=100)
        parts.extend([crown, shank])

        # Curved twin flukes at the base
        for sx in (-1, 1):
            fluke = s3d.at(s3d.material(s3d.box(f"anchor_fluke_{sx}", 220, 48, 110), *STEEL),
                           x=sx * 220, z=20, ry=sx * 24)
            parts.append(fluke)

        # Oak cross-stock beam near the top
        stock = s3d.at(s3d.material(s3d.box("anchor_cross_stock", 940, 64, 64), *OAK), z=1080)
        parts.append(stock)

        # Top mooring ring
        ring = s3d.at(s3d.material(s3d.torus("anchor_mooring_ring", 180, 34), *STEEL), z=1290, rx=90)
        parts.append(ring)

    return s3d.assembly("pirate_heavy_fluke_anchor", *parts)
