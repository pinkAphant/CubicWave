"""Compact town fire-engine pumper with side ladder and beacon bar."""
import sand3d as s3d

RED = ("painted_metal", "#C82624")
CHROME = ("chrome", "#CFD6DC")
BEACON = ("light", "#FF3828")
RUBBER = ("rubber", "#1E2024")
GLASS = ("glass", "#243848")
STEEL = ("steel", "#2A2E34")

WHEEL_D = 680
AXLE_Y = -1520
AXLE_Z = WHEEL_D // 2


def _hull_profile():
    return [
        (-1020, 0),
        (1020, 0),
        (1060, 1080),
        (1020, 1320),
        (620, 1360),
        (420, 2020),
        (-880, 2020),
        (-1040, 1780),
    ]


def _wheel(name, side):
    with s3d.facets(14):
        tire = s3d.at(
            s3d.material(s3d.cylinder(f"{name}_tire", WHEEL_D, 240), *RUBBER),
            x=side * 920,
            y=AXLE_Y,
            z=AXLE_Z,
            ry=90,
        )
        hub = s3d.at(
            s3d.material(s3d.cylinder(f"{name}_hub", 340, 260), *CHROME),
            x=side * 915,
            y=AXLE_Y,
            z=AXLE_Z,
            ry=90,
        )
    return [tire, hub]


def build():
    parts = []
    hull = s3d.extrude("pumper_hull", s3d.poly(_hull_profile()), 2040)
    hull = s3d.at(hull, rx=90, x=-1020, y=0, z=0)
    parts.append(s3d.material(hull, *RED))

    parts.append(s3d.at(s3d.material(s3d.box("front_bumper", 2120, 140, 180), *CHROME), y=-2640, z=220))
    parts.append(s3d.at(s3d.material(s3d.box("rear_bumper", 2100, 120, 160), *CHROME), y=2650, z=240))

    for side, tag in ((-1, "l"), (1, "r")):
        parts.extend(_wheel(f"wheel_{tag}", side))
        parts.append(s3d.at(s3d.material(s3d.box(f"windshield_{tag}", 24, 520, 520), *GLASS), x=side * 1036, y=-620, z=1280))
        parts.append(s3d.at(s3d.material(s3d.box(f"side_window_{tag}", 24, 480, 460), *GLASS), x=side * 1036, y=120, z=1320))
        parts.append(s3d.at(s3d.material(s3d.box(f"mirror_{tag}", 120, 60, 120), *CHROME), x=side * 1080, y=-980, z=1320))

    # Chrome pump control panel on rear deck
    parts.append(s3d.at(s3d.material(s3d.box("pump_panel", 760, 220, 420), *CHROME), y=2180, z=1360))
    with s3d.facets(10):
        for i, gx in enumerate((-220, 0, 220)):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"pump_valve_{i}", 120, 160), *CHROME), x=gx, y=2280, z=1560, rx=90))

    # Side-mounted extension ladder
    for side, tag in ((-1, "l"), (1, "r")):
        parts.append(s3d.at(s3d.material(s3d.box(f"ladder_rail_{tag}", 36, 3200, 48), *CHROME), x=side * 1060, y=200, z=1920))
    for i in range(8):
        parts.append(s3d.at(s3d.material(s3d.box(f"ladder_rung_{i}", 2120, 36, 36), *CHROME), y=-1200 + i * 400, z=1926))

    # Roof beacon bar
    parts.append(s3d.at(s3d.material(s3d.box("beacon_bar", 1100, 260, 140), *BEACON), y=-680, z=2020))
    parts.append(s3d.at(s3d.material(s3d.box("beacon_base", 1160, 300, 40), *STEEL), y=-680, z=2000))

    return s3d.assembly("roadtrip_mini_fire_pumper", *parts)
