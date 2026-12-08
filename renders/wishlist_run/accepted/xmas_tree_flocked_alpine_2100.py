"""Snow-flocked alpine pine Christmas tree with 6 frosted bough tiers."""
import sand3d as s3d

STEEL = ("steel", "#22252A")
OAK = ("oak", "#5C3A21")
SNOW = ("snow", "#EEF4F7")
LIGHT = ("light", "#FFE45E")
BRASS = ("brass", "#D4A843")

WIDTH = 1100
HEIGHT = 2100


def build():
    parts = []
    with s3d.facets(8):
        # 4-leg folding steel stand seated at z=0
        for i, (lx, ly) in enumerate([(-140, -140), (140, -140), (-140, 140), (140, 140)]):
            parts.append(s3d.at(s3d.material(s3d.box(f"stand_leg_{i}", 24, 24, 120), *STEEL), x=lx, y=ly, z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("stand_hub", 120, 40), *STEEL), z=100))
        # Central oak trunk pole
        parts.append(s3d.at(s3d.material(s3d.cylinder("trunk_pole", 56, 1920), *OAK), z=120))

        # 6 tiered frosted pine-bough cones (d=1100 at base, top at z=2020)
        tiers = [
            (1100, 420, 140),
            (920, 380, 420),
            (740, 340, 680),
            (560, 300, 920),
            (380, 260, 1140),
            (220, 220, 1340),
        ]
        for i, (d, h, z0) in enumerate(tiers):
            parts.append(s3d.at(s3d.material(s3d.cone(f"snow_bough_{i}", d, h, d2=0), *SNOW), z=z0))

        # Warm bulb beads around lower tiers
        for i in range(8):
            import math
            ang = i * 45
            rad = 380
            bx = int(rad * math.cos(math.radians(ang)))
            by = int(rad * math.sin(math.radians(ang)))
            parts.append(s3d.at(s3d.material(s3d.sphere(f"bulb_{i}", 36), *LIGHT), x=bx, y=by, z=480))

        # Brass finial spire at top (z=1560..2100)
        with s3d.facets(6):
            parts.append(s3d.at(s3d.material(s3d.cone("finial_spire", 120, 540, d2=0), *BRASS), z=1560))

    return s3d.assembly("xmas_tree_flocked_alpine_2100", *parts)
