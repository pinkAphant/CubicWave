"""Compact urban street-sweeper truck with twin curb brooms and amber beacon."""
import sand3d as s3d

YELLOW = ("painted_metal", "#D8A424")
DARK = ("painted_metal", "#242628")
GLASS = ("glass", "#9ED0EC")
RUBBER = ("rubber", "#1C1E22")
AMBER = ("light", "#FFAA28")
STEEL = ("steel", "#4C5258")

WIDTH = 1480
LENGTH = 3240
HEIGHT = 2060


def build():
    parts = []
    # 4 wheels (d=480, z=0..480)
    with s3d.facets(12):
        for side, wx in [("left", -640), ("right", 640)]:
            for pos, wy in [("front", -960), ("rear", 960)]:
                wheel = s3d.at(
                    s3d.material(s3d.cylinder(f"wheel_{side}_{pos}", 480, 120), *RUBBER),
                    x=wx - 60,
                    y=wy,
                    z=240,
                    ry=90,
                )
                parts.append(wheel)

    # Main chassis deck (1480 x 3240 x 120 at z=480..600)
    chassis = s3d.at(s3d.material(s3d.box("chassis_deck", WIDTH, LENGTH, 120), *DARK), z=480)
    parts.append(chassis)

    # Front glass-front cab (y=-1580..-480, z=600..1820)
    cab_floor = s3d.at(s3d.material(s3d.box("cab_floor", 1320, 1100, 60), *YELLOW), y=-1030, z=600)
    cab_roof = s3d.at(s3d.material(s3d.box("cab_roof", 1340, 1120, 80), *YELLOW), y=-1030, z=1740)
    parts.extend([cab_floor, cab_roof])

    for side, cx in [("left", -630), ("right", 630)]:
        cab_side = s3d.at(s3d.material(s3d.box(f"cab_side_{side}", 40, 1080, 1080), *YELLOW), x=cx, y=-1030, z=660)
        parts.append(cab_side)

    cab_windshield = s3d.at(s3d.material(s3d.box("cab_windshield", 1220, 30, 1080), *GLASS), y=-1560, z=660)
    parts.append(cab_windshield)

    # Rear vacuum hopper (y=-400..1560, z=600..1640)
    hopper = s3d.at(s3d.material(s3d.box("vacuum_hopper", 1360, 1960, 1040), *YELLOW), y=580, z=600)
    hopper_lid = s3d.at(s3d.material(s3d.box("hopper_lid", 1380, 1980, 60), *DARK), y=580, z=1640)
    parts.extend([hopper, hopper_lid])

    # Twin spinning curb broom discs up front (d=480, z=0..480)
    with s3d.facets(12):
        for side, bx in [("left", -480), ("right", 480)]:
            broom = s3d.at(
                s3d.material(s3d.cylinder(f"curb_broom_{side}", 480, 120), *DARK),
                x=bx - 60,
                y=-1520,
                z=240,
                ry=90,
            )
            parts.append(broom)

    # Amber beacon on cab roof (z=1820..2060)
    beacon_base = s3d.at(s3d.material(s3d.box("beacon_base", 160, 160, 60), *DARK), y=-1030, z=1820)
    with s3d.facets(12):
        beacon_light = s3d.at(
            s3d.material(s3d.cylinder("beacon_light", 140, 180), *AMBER),
            y=-1030,
            z=1880,
        )
    parts.extend([beacon_base, beacon_light])

    return s3d.assembly("utility_street_sweeper_cart", *parts)
