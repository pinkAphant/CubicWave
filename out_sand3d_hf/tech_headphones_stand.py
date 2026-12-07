"""Over-ear studio headphones resting on a walnut T-bar desk stand."""
import sand3d as s3d

WALNUT = ("walnut", "#6A4426")
LEATHER = ("leather", "#24262A")
STEEL = ("brushed_steel", "#C6CBCF")
FOAM = ("foam", "#383B42")


def build():
    parts = []

    # Walnut T-bar desk stand (150 mm dia base, 250 mm tall)
    with s3d.facets(12):
        base = s3d.at(
            s3d.material(s3d.cylinder("stand_walnut_base", 150, 18), *WALNUT),
            z=0,
        )
        parts.append(base)

    pillar = s3d.at(
        s3d.material(s3d.box("stand_walnut_pillar", 26, 26, 224), *WALNUT),
        z=18,
    )
    saddle = s3d.at(
        s3d.material(s3d.box("stand_saddle_cradle", 64, 70, 16), *WALNUT),
        z=236,
    )
    parts.extend([pillar, saddle])

    # Thick padded black leather headband arch (top at z=280)
    headband_top = s3d.at(
        s3d.material(s3d.box("headband_top_pad", 120, 34, 28), *LEATHER),
        z=252,
    )
    parts.append(headband_top)

    for side, sx in (("left", -1), ("right", 1)):
        arch_arm = s3d.at(
            s3d.material(s3d.box(f"headband_arm_{side}", 24, 30, 88), *LEATHER),
            x=sx * 64,
            y=0,
            z=176,
            ry=-sx * 16,
        )
        yoke = s3d.at(
            s3d.material(s3d.box(f"steel_yoke_{side}", 18, 22, 56), *STEEL),
            x=sx * 82,
            y=0,
            z=124,
        )
        parts.extend([arch_arm, yoke])

        with s3d.facets(12):
            earcup = s3d.at(
                s3d.material(s3d.cylinder(f"earcup_shell_{side}", 84, 28), *LEATHER),
                x=sx * 66 if sx == 1 else sx * 94,
                y=0,
                z=108,
                ry=90,
            )
            cushion = s3d.at(
                s3d.material(s3d.cylinder(f"ear_cushion_{side}", 80, 22), *FOAM),
                x=sx * 46 if sx == 1 else sx * 68,
                y=0,
                z=108,
                ry=90,
            )
            parts.extend([earcup, cushion])

    return s3d.assembly("tech_headphones_stand", *parts)
