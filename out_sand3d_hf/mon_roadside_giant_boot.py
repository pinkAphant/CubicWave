"""Playful roadside Americana giant cowboy boot landmark at z=0."""
import sand3d as s3d

CONCRETE = ("concrete", "#9A9E9F")
RUBBER = ("rubber", "#222428")
LEATHER = ("glossy_plastic", "#7A4222")
CREAM = ("ceramic", "#EDE4D0")
CHROME = ("chrome", "#D8DEE6")


def build():
    parts = []

    # Heavy rectangular concrete pad (1600 x 2900 x 240 mm)
    pad = s3d.at(
        s3d.material(s3d.box("concrete_pad", 1600, 2900, 240), *CONCRETE),
        x=0,
        y=0,
        z=0,
    )
    parts.append(pad)

    # Thick dark rubber sole & stacked angled heel (z = 238 .. 720)
    sole = s3d.at(
        s3d.material(s3d.box("rubber_sole", 1040, 2180, 120), *RUBBER),
        x=0,
        y=180,
        z=238,
    )
    heel_low = s3d.at(
        s3d.material(s3d.box("stacked_heel_lower", 880, 720, 200), *RUBBER),
        x=0,
        y=-550,
        z=352,
    )
    heel_top = s3d.at(
        s3d.material(s3d.box("stacked_heel_upper", 920, 760, 180), *LEATHER),
        x=0,
        y=-530,
        z=548,
    )
    parts.extend([sole, heel_low, heel_top])

    # Rounded toe vamp extending forward along +Y (z = 360 .. 1180)
    with s3d.facets(10):
        vamp = s3d.at(
            s3d.material(
                s3d.loft(
                    "boot_vamp",
                    s3d.at(s3d.ellipse(980, 1460), z=360),
                    s3d.at(s3d.ellipse(760, 1180), z=760),
                    s3d.at(s3d.ellipse(680, 720), z=1180),
                ),
                *LEATHER,
            ),
            x=0,
            y=480,
            z=0,
        )
        toe_cap = s3d.at(
            s3d.material(s3d.dome("toe_cap", 840, 420), *LEATHER),
            x=0,
            y=830,
            z=366,
        )
        # Tall scalloped calf shaft (z = 720 .. 4400)
        shaft = s3d.at(
            s3d.material(
                s3d.loft(
                    "boot_shaft",
                    s3d.at(s3d.ellipse(940, 1080), z=710),
                    s3d.at(s3d.ellipse(980, 1140), z=2400),
                    s3d.at(s3d.ellipse(1140, 1260), z=4320),
                ),
                *LEATHER,
            ),
            x=0,
            y=-320,
            z=0,
        )
        collar_trim = s3d.at(
            s3d.material(s3d.cylinder("scallop_collar", 1160, 90), *CREAM),
            x=0,
            y=-320,
            z=4310,
        )
        parts.extend([vamp, toe_cap, shaft, collar_trim])

    # Twin side pull-straps
    for sx in (-1, 1):
        strap = s3d.at(
            s3d.material(s3d.box(f"pull_strap_{sx}", 90, 160, 520), *LEATHER),
            x=sx * 580,
            y=-320,
            z=3840,
        )
        parts.append(strap)

    # Geometric stitched-chevron relief panels in cream ceramic/plastic
    for sx in (-1, 1):
        for cz in (1700, 2500, 3300):
            chevron = s3d.at(
                s3d.material(s3d.box(f"chevron_relief_{sx}_{cz}", 44, 480, 260), *CREAM),
                x=sx * 465,
                y=-320,
                z=cz,
                rx=18 if cz % 2 == 0 else -18,
            )
            parts.append(chevron)

    # Chrome decorative spur rowel projecting from heel
    with s3d.facets(8):
        spur_arm = s3d.at(
            s3d.material(s3d.cylinder("spur_arm", 64, 240), *CHROME),
            x=0,
            y=-880,
            z=560,
            rx=90,
        )
        spur_rowel = s3d.at(
            s3d.material(s3d.cylinder("spur_rowel", 260, 44), *CHROME),
            x=-22,
            y=-1120,
            z=560,
            ry=90,
        )
        parts.extend([spur_arm, spur_rowel])

    return s3d.assembly("mon_roadside_giant_boot", *parts)
