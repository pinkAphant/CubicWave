"""Manual hydraulic warehouse pallet jack with articulated steering tiller."""
import sand3d as s3d

ORANGE = ("painted_metal", "#E65A1C")
BLACK = ("painted_metal", "#22252A")
NYLON = ("plastic", "#EAE8E0")
STEEL = ("brushed_steel", "#B0B6BE")


def build():
    parts = []

    for sx in (-1, 1):
        tine = s3d.at(
            s3d.material(s3d.box(f"fork_tine_{sx}", 155, 1150, 58), *ORANGE),
            x=sx * 202,
            y=-185,
            z=26,
        )
        parts.append(tine)
        with s3d.facets(8):
            roller = s3d.at(
                s3d.material(s3d.cylinder(f"entry_roller_{sx}", 56, 70), *NYLON),
                x=sx * 202 - 35,
                y=-690,
                z=28,
                ry=90,
            )
            parts.append(roller)

    rear_frame = s3d.at(
        s3d.material(s3d.box("rear_cross_frame", 560, 140, 120), *ORANGE),
        x=0,
        y=450,
        z=56,
    )
    with s3d.facets(10):
        pump_body = s3d.at(
            s3d.material(s3d.cylinder("hydraulic_pump", 120, 280), *ORANGE),
            x=0,
            y=530,
            z=150,
        )
        pump_piston = s3d.at(
            s3d.material(s3d.cylinder("pump_piston", 52, 110), *STEEL),
            x=0,
            y=530,
            z=420,
        )
        parts.extend([rear_frame, pump_body, pump_piston])

        for sx in (-1, 1):
            steer_wheel = s3d.at(
                s3d.material(s3d.cylinder(f"steer_wheel_{sx}", 160, 48), *BLACK),
                x=sx * 85 - 24,
                y=530,
                z=80,
                ry=90,
            )
            parts.append(steer_wheel)

    with s3d.facets(8):
        tiller_base = s3d.at(
            s3d.material(s3d.box("tiller_pivot_yoke", 92, 82, 92), *BLACK),
            x=0,
            y=530,
            z=260,
        )
        tiller_stem = s3d.at(
            s3d.material(s3d.cylinder("tiller_stem", 34, 830), *ORANGE),
            x=0,
            y=530,
            z=320,
            rx=-14,
        )
        tiller_collar = s3d.at(
            s3d.material(s3d.box("tiller_collar", 60, 44, 44), *BLACK),
            x=0,
            y=735,
            z=1090,
        )
        grip_bar = s3d.at(
            s3d.material(s3d.cylinder("tiller_grip_bar", 26, 220), *BLACK),
            x=-110,
            y=747,
            z=1207,
            ry=90,
        )
        grip_sides = []
        for sx in (-1, 1):
            grip_side = s3d.at(
                s3d.material(s3d.cylinder(f"tiller_grip_side_{sx}", 24, 175), *BLACK),
                x=sx * 52,
                y=747,
                z=1055,
                ry=-sx * 32,
            )
            grip_sides.append(grip_side)

        tiller_group = s3d.group(
            "tiller_group", tiller_base, tiller_stem, tiller_collar, grip_bar, *grip_sides
        )

    steer_joint = s3d.joint(
        "tiller_steer",
        tiller_group,
        on=s3d.bbox(pump_body, "+Z"),
        kind="revolute",
        axis="Z",
        range=(-80, 80),
    )

    return s3d.assembly("ind_pallet_jack_manual", *parts, steer_joint)
