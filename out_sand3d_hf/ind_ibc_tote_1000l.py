"""Industrial 1000L caged IBC bulk liquid tote on galvanized pallet base."""
import sand3d as s3d

GALV = ("brushed_steel", "#9AA2AA")
TANK = ("plastic", "#E6ECEE")
RED = ("glossy_plastic", "#CC2924")
DARK = ("painted_metal", "#2A2E34")

W = 1200
D = 1000
H = 1160


def build():
    parts = []

    pallet_top = s3d.at(
        s3d.material(s3d.box("pallet_deck", W - 16, D - 16, 24), *GALV),
        x=0,
        y=0,
        z=116,
    )
    parts.append(pallet_top)

    for sx in (-1, 0, 1):
        for sy in (-1, 0, 1):
            foot = s3d.at(
                s3d.material(s3d.box(f"pallet_foot_{sx}_{sy}", 140, 120, 104), *GALV),
                x=sx * (W // 2 - 80),
                y=sy * (D // 2 - 70),
                z=14,
            )
            parts.append(foot)

    for sy in (-1, 1):
        runner = s3d.at(
            s3d.material(s3d.box(f"pallet_runner_{sy}", W - 16, 80, 18), *GALV),
            x=0,
            y=sy * (D // 2 - 70),
            z=0,
        )
        parts.append(runner)

    tank = s3d.at(
        s3d.material(s3d.box("ibc_liquid_tank", W - 64, D - 64, 982), *TANK),
        x=0,
        y=0,
        z=138,
    )
    parts.append(tank)

    with s3d.facets(8):
        fill_cap = s3d.at(
            s3d.material(s3d.cylinder("top_fill_cap", 180, 42), *RED),
            x=0,
            y=0,
            z=1118,
        )
        drain_valve = s3d.at(
            s3d.material(s3d.cylinder("bottom_drain_valve", 68, 56), *DARK),
            x=0,
            y=-440,
            z=195,
            rx=90,
        )
        parts.extend([fill_cap, drain_valve])

    # Welded 16 mm galvanized steel tubular cage bars (stepped 4 mm to avoid coplanar planes)
    for rz in (220, 460, 700, 940, 1120):
        for sy in (-1, 1):
            bar_x = s3d.at(
                s3d.material(s3d.box(f"cage_h_x_{rz}_{sy}", W - 12, 16, 16), *GALV),
                x=0,
                y=sy * 484,
                z=rz,
            )
            parts.append(bar_x)
        for sx in (-1, 1):
            bar_y = s3d.at(
                s3d.material(s3d.box(f"cage_h_y_{rz}_{sx}", 16, D - 24, 16), *GALV),
                x=sx * 582,
                y=0,
                z=rz - 4,
            )
            parts.append(bar_y)

    for sx in (-590, -300, 0, 300, 590):
        for sy in (-1, 1):
            post = s3d.at(
                s3d.material(s3d.box(f"cage_v_f_{sx}_{sy}", 16, 16, 1004), *GALV),
                x=sx,
                y=sy * 492,
                z=136,
            )
            parts.append(post)

    for sy in (-240, 0, 240):
        for sx in (-1, 1):
            post = s3d.at(
                s3d.material(s3d.box(f"cage_v_s_{sy}_{sx}", 16, 16, 1004), *GALV),
                x=sx * 592,
                y=sy,
                z=136,
            )
            parts.append(post)

    plate = s3d.at(
        s3d.material(s3d.box("front_nameplate", 380, 10, 220), *GALV),
        x=0,
        y=-474,
        z=710,
    )
    parts.append(plate)

    return s3d.assembly("ind_ibc_tote_1000l", *parts)
