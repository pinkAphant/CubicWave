"""Four-tier Valentine chocolate fondue fountain with dipped strawberries."""
import sand3d as s3d

CHROME = ("chrome", "#CFD8E0")
CHOCOLATE = ("plastic", "#4A281A")
STRAWBERRY = ("plastic", "#D82438")

WIDTH = 320
DEPTH = 320
HEIGHT = 560


def build():
    parts = []
    # Heated chrome basin at z=0..90 (d=320)
    with s3d.facets(12):
        basin_outer = s3d.at(
            s3d.material(s3d.cylinder("fondue_heated_basin", 320, 90), *CHROME),
            x=0,
            y=0,
            z=0,
        )
        basin_cav = s3d.at(
            s3d.cylinder("fondue_basin_cavity", 270, 64),
            x=0,
            y=0,
            z=26,
        )
        basin = s3d.cut(basin_outer, basin_cav)
        parts.append(basin)

        # Central chrome auger column (d=48, z=26..560)
        column = s3d.at(
            s3d.material(s3d.cylinder("central_auger_column", 48, 534), *CHROME),
            x=0,
            y=0,
            z=26,
        )
        parts.append(column)

        # Three cascading chocolate tiers (d=280, 210, 140)
        for idx, (d_tier, z_tier) in enumerate(((280, 140), (210, 270), (140, 400))):
            tier = s3d.at(
                s3d.material(s3d.cone(f"chocolate_tier_{idx + 1}", d_tier, 56, d2=d_tier - 40), *CHOCOLATE),
                x=0,
                y=0,
                z=z_tier,
            )
            parts.append(tier)

        # Dipped strawberries resting on tiers
        with s3d.facets(6):
            for idx, (sx, sy, sz) in enumerate(((90, 0, 184), (-90, 0, 184), (0, 90, 184), (0, -90, 184), (0, 0, 444))):
                berry = s3d.at(
                    s3d.material(s3d.cone(f"dipped_strawberry_{idx + 1}", 36, 48, d2=10), *STRAWBERRY),
                    x=sx,
                    y=sy,
                    z=sz,
                )
                parts.append(berry)

    return s3d.assembly("sd_cupid_fountain_chocolate_fondue_tower", *parts)
