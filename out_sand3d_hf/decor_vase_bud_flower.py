"""Small cream ceramic fluted bud vase holding 3 chunky low-poly tulip stems."""
import math
import sand3d as s3d

CERAMIC = ("ceramic", "#F4EFE5")
STEM = ("leaf", "#3D8049")
CORAL = ("ceramic", "#E85E54")
YELLOW = ("ceramic", "#F2C944")
LAVENDER = ("ceramic", "#A87CD9")


def build():
    vase_profile = s3d.poly([
        (0, 0),
        (34, 0),
        (48, 52),
        (42, 104),
        (26, 134),
        (34, 154),
        (22, 154),
        (16, 132),
        (30, 100),
        (32, 52),
        (22, 14),
        (0, 14),
    ])
    with s3d.facets(12):
        vase = s3d.at(
            s3d.material(s3d.revolve("ceramic_bud_vase", vase_profile, angle=360), *CERAMIC),
            z=0,
        )

    # 3 chunky tulip stems (>=10 mm dia) resting on interior floor z=14
    with s3d.facets(6):
        # Stem 1: tilted left (-X) and slightly back (+Y)
        a1 = -7
        l1 = 210
        stem_1 = s3d.at(
            s3d.material(s3d.cylinder("tulip_stem_coral", 10, l1), *STEM),
            x=-10,
            y=28,
            z=14,
            ry=a1,
        )
        bud_1 = s3d.at(
            s3d.material(s3d.cone("tulip_bud_coral", 16, 42, d2=40), *CORAL),
            x=-10 + round(l1 * math.sin(math.radians(a1))),
            y=28,
            z=14 + round(l1 * math.cos(math.radians(a1))) - 4,
            ry=a1,
        )

        # Stem 2: tilted right (+X), tallest to reach z=274
        a2 = 7
        l2 = 220
        stem_2 = s3d.at(
            s3d.material(s3d.cylinder("tulip_stem_yellow", 10, l2), *STEM),
            x=10,
            y=12,
            z=14,
            ry=a2,
        )
        bud_2 = s3d.at(
            s3d.material(s3d.cone("tulip_bud_yellow", 16, 44, d2=40), *YELLOW),
            x=10 + round(l2 * math.sin(math.radians(a2))),
            y=12,
            z=14 + round(l2 * math.cos(math.radians(a2))) - 4,
            ry=a2,
        )

        # Stem 3: tilted forward (-Y)
        a3 = 12
        l3 = 198
        stem_3 = s3d.at(
            s3d.material(s3d.cylinder("tulip_stem_lavender", 10, l3), *STEM),
            x=0,
            y=-14,
            z=14,
            rx=a3,
        )
        bud_3 = s3d.at(
            s3d.material(s3d.cone("tulip_bud_lavender", 16, 42, d2=40), *LAVENDER),
            x=0,
            y=-14 - round(l3 * math.sin(math.radians(a3))),
            z=14 + round(l3 * math.cos(math.radians(a3))) - 4,
            rx=a3,
        )

    return s3d.assembly(
        "decor_vase_bud_flower",
        vase,
        stem_1,
        stem_2,
        stem_3,
        bud_1,
        bud_2,
        bud_3,
    )
