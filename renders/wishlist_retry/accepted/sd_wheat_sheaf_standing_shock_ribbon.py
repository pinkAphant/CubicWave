"""Standing dried wheat sheaf bundle cinched with a burgundy satin ribbon."""
import sand3d as s3d

PINE = ("pine", "#D6B056")
BURGUNDY = ("fabric", "#A83224")
GOLD = ("oak", "#E2B84A")


def build():
    parts = []
    with s3d.facets(12):
        # Flared hourglass stalk bundle seated at z=0
        lower = s3d.at(
            s3d.material(s3d.cone("sheaf_lower_stalks", 220, 420, d2=120), *PINE),
            z=0,
        )
        upper = s3d.at(
            s3d.material(s3d.cone("sheaf_upper_stalks", 120, 340, d2=260), *PINE),
            z=420,
        )
        parts.extend([lower, upper])

        # Cinched burgundy satin ribbon at the waist
        ribbon = s3d.at(
            s3d.material(s3d.cylinder("satin_ribbon_band", 136, 48), *BURGUNDY),
            z=400,
        )
        parts.append(ribbon)

        # Fanned seed heads
        for i, (sx, sy, ang) in enumerate([
            (-70, 0, 18),
            (0, -40, 0),
            (70, 0, -18),
            (-35, 40, 10),
            (35, 40, -10),
        ]):
            head = s3d.at(
                s3d.material(s3d.cylinder(f"wheat_seed_head_{i}", 44, 180), *GOLD),
                x=sx,
                y=sy,
                z=740,
                ry=ang,
            )
            parts.append(head)

    return s3d.assembly("sd_wheat_sheaf_standing_shock_ribbon", *parts)
