"""Single-axle mesh-side utility trailer with fold-down rear ramp gate."""
import sand3d as s3d

STEEL = ("steel", "#2E3238")
PINE = ("pine", "#9A764C")
RUBBER = ("rubber", "#1E2024")

W, L, H = 1580, 3040, 1080


def build():
    parts = []
    # Single-axle rubber tires at z=0 (d=520, w=160, x=+-710 -> 1580 mm wide)
    with s3d.facets(10):
        for side, sx in [("left", -1), ("right", 1)]:
            wheel = s3d.at(
                s3d.material(s3d.cylinder(f"trailer_tire_{side}", 520, 160), *RUBBER),
                x=sx * 710 - 80,
                y=-200,
                z=260,
                ry=90,
            )
            parts.append(wheel)

    # Angle-iron frame rails (z=220..280)
    for side, sx in [("left", -1), ("right", 1)]:
        rail = s3d.at(
            s3d.material(s3d.box(f"frame_rail_{side}", 60, L, 60), *STEEL),
            x=sx * 720,
            y=0,
            z=220,
        )
        parts.append(rail)

    # Pine plank floor (z=280..320)
    floor = s3d.at(
        s3d.material(s3d.box("pine_plank_floor", 1420, L - 80, 40), *PINE),
        y=0,
        z=280,
    )
    parts.append(floor)

    # Expanded-metal side rails (z=320..1080)
    for side, sx in [("left", -1), ("right", 1)]:
        for post_y in (-1440, 0, 1440):
            post = s3d.at(
                s3d.material(s3d.box(f"side_post_{side}_{post_y}", 40, 40, 760), *STEEL),
                x=sx * 720,
                y=post_y,
                z=320,
            )
            parts.append(post)
        top_rail = s3d.at(
            s3d.material(s3d.box(f"side_top_rail_{side}", 40, L, 40), *STEEL),
            x=sx * 720,
            y=0,
            z=1040,
        )
        mid_rail = s3d.at(
            s3d.material(s3d.box(f"side_mid_rail_{side}", 30, L - 80, 30), *STEEL),
            x=sx * 720,
            y=0,
            z=680,
        )
        parts.extend([top_rail, mid_rail])

    # Front headboard (y=+1480)
    front_head = s3d.at(
        s3d.material(s3d.box("front_headboard", 1420, 40, 760), *STEEL),
        y=1480,
        z=320,
    )
    parts.append(front_head)

    # Fold-down rear ramp gate (y=-1480) on s3d.joint('gate_hinge')
    ramp_panel = s3d.at(
        s3d.material(s3d.box("rear_ramp_gate", 1420, 40, 720), *STEEL),
        y=-1480,
        z=320,
    )
    ramp_group = s3d.group("rear_ramp_group", ramp_panel)
    s3d.joint(
        "gate_hinge",
        ramp_group,
        on=s3d.bbox(floor, "-Y"),
        kind="revolute",
        axis="X",
        range=(0, 90),
    )
    parts.append(ramp_group)

    return s3d.assembly("trailer_utility_mesh_single", *parts)
