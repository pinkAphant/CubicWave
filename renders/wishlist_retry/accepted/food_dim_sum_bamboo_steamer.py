"""Two-tier stacked bamboo dim sum steamer baskets with open top revealing dumplings."""
import sand3d as s3d

PINE = ("pine", "#D4A86A")
SNOW = ("snow", "#F6F2E8")
GOLD = ("plastic", "#FFCA3A")

W = 240
D = 240


def build():
    parts = []
    # Lower steamer basket (z=0..82)
    with s3d.facets(8):
        lower_basket = s3d.at(
            s3d.material(s3d.cylinder("steamer_lower_basket", 220, 82), *PINE),
            z=0,
        )
        lower_rim = s3d.at(
            s3d.material(s3d.torus("steamer_lower_rim", 224, 16), *PINE),
            z=74,
        )
        parts.extend([lower_basket, lower_rim])

        # Upper steamer basket (z=82..164)
        upper_basket = s3d.at(
            s3d.material(s3d.cylinder("steamer_upper_basket", 220, 82), *PINE),
            z=82,
        )
        upper_rim = s3d.at(
            s3d.material(s3d.torus("steamer_upper_rim", 224, 16), *PINE),
            z=156,
        )
        parts.extend([upper_basket, upper_rim])

        # Pleated baozi buns & siu mai on top (z=164..195)
        with s3d.facets(6):
            for i, (dx, dy) in enumerate(((-42, -38), (42, -38), (-42, 42), (42, 42))):
                if i < 2:
                    parts.append(
                        s3d.at(
                            s3d.material(s3d.dome(f"baozi_bun_{i}", 56, 32), *SNOW),
                            x=dx,
                            y=dy,
                            z=163,
                        )
                    )
                else:
                    parts.append(
                        s3d.at(
                            s3d.material(s3d.cylinder(f"siu_mai_{i}", 52, 30), *GOLD),
                            x=dx,
                            y=dy,
                            z=163,
                        )
                    )

    return s3d.assembly("food_dim_sum_bamboo_steamer", *parts)
