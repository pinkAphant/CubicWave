"""Tall fluted fountain glass ice cream sundae with three scoops, whipped cream, and cherry."""
import sand3d as s3d

GLASS = ("glass", "#e6f4fa")
SNOW = ("snow", "#f6f2e8")
PINK = ("snow", "#f28ab2")
CHOC = ("snow", "#6e3820")
CHERRY = ("glossy_plastic", "#d42626")


def build():
    parts = []
    with s3d.facets(8):
        # Fluted glass tulip cup (z=0..115)
        foot = s3d.at(s3d.material(s3d.cylinder("glass_foot", 64, 10), *GLASS), z=0)
        stem = s3d.at(s3d.material(s3d.cylinder("glass_stem", 16, 42), *GLASS), z=10)
        cup = s3d.at(s3d.material(s3d.cone("glass_tulip_cup", 42, 63, d2=104), *GLASS), z=52)
        parts.extend([foot, stem, cup])

        # Three stacked scoops (z=100..175)
        s1 = s3d.at(s3d.material(s3d.sphere("scoop_vanilla", 76), *SNOW), z=100)
        s2 = s3d.at(s3d.material(s3d.sphere("scoop_strawberry", 68), *PINK), z=132)
        s3 = s3d.at(s3d.material(s3d.sphere("scoop_chocolate", 60), *CHOC), z=158)
        parts.extend([s1, s2, s3])

        # Whipped cream peak + cherry (z=175..195)
        with s3d.facets(6):
            cream = s3d.at(s3d.material(s3d.cone("whipped_cream_peak", 34, 12, d2=8), *SNOW), z=175)
            cherry = s3d.at(s3d.material(s3d.sphere("top_cherry", 16), *CHERRY), z=179)
        parts.extend([cream, cherry])

    return s3d.assembly("food_ice_cream_sundae_tall", *parts)
