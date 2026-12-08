"""Ruggedized Pelican-style hard equipment rifle case."""
import sand3d as s3d

OLIVE = ("plastic", "#4C583E")
DARK = ("plastic", "#24282A")
STEEL = ("brushed_steel", "#A4ACB4")
RUBBER = ("rubber", "#1E2024")


def build():
    parts = []
    # Lower olive polymer shell (1180 x 420 x 110 at z=0)
    lower = s3d.at(
        s3d.material(s3d.box("case_lower_shell", 1180, 420, 110), *OLIVE),
        z=0,
    )
    parts.append(lower)

    # 6 snap latches (3 front, 3 back)
    for i, lx in enumerate((-420, 0, 420)):
        parts.append(
            s3d.at(
                s3d.material(s3d.box(f"case_latch_f_{i}", 48, 18, 44), *STEEL),
                x=lx,
                y=-216,
                z=76,
            )
        )
        parts.append(
            s3d.at(
                s3d.material(s3d.box(f"case_latch_b_{i}", 48, 18, 44), *STEEL),
                x=lx,
                y=216,
                z=76,
            )
        )

    # Pressure purge valve on side
    with s3d.facets(8):
        parts.append(
            s3d.at(
                s3d.material(s3d.cylinder("purge_valve", 28, 24), *DARK),
                x=590,
                y=0,
                z=55,
                ry=90,
            )
        )

    # Hinged upper shell (z=110..165)
    lid = s3d.at(
        s3d.material(s3d.box("case_upper_lid", 1180, 420, 55), *OLIVE),
        z=110,
    )
    lid_grp = s3d.group("case_lid_group", lid)
    parts.append(
        s3d.joint(
            "case_lid_hinge",
            lid_grp,
            on=s3d.bbox(lower, "+Y+Z"),
            kind="revolute",
            axis="X",
            range=(0, 105),
        )
    )

    return s3d.assembly("wasteland_pelican_rifle_case", *parts)
