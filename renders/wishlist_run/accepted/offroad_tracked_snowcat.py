"""Alpine tracked snowcat groomer with twin rubber track pods and front blade."""
import sand3d as s3d

ORANGE = ("painted_metal", "#D85824")
STEEL = ("steel", "#32363A")
RUBBER = ("rubber", "#1E2024")
GLASS = ("glass", "#D8EEF4")
LIGHT = ("light", "#FFE49A")

WIDTH = 2320
LENGTH = 4480


def build():
    parts = []
    # Wide rubber twin track pods seated at z=0
    with s3d.facets(12):
        for side, sx in [("left", -1), ("right", 1)]:
            track = s3d.at(
                s3d.material(s3d.cylinder(f"track_pod_{side}", 620, 1620), *RUBBER),
                x=sx * 860,
                y=120,
                z=310,
                rx=90,
            )
            parts.append(track)

    # Central chassis spine connecting tracks to body
    chassis = s3d.at(s3d.material(s3d.box("chassis_spine", 1640, 3400, 260), *STEEL), y=100, z=260)
    parts.append(chassis)

    # Lower hull body
    hull = s3d.at(s3d.material(s3d.box("snowcat_hull", 1560, 3200, 680), *ORANGE), y=140, z=520)
    parts.append(hull)

    # Enclosed cab with forward-canted windshield
    cab_floor = s3d.at(s3d.material(s3d.box("cab_floor", 1480, 1520, 80), *ORANGE), y=-240, z=1200)
    cab_roof = s3d.at(s3d.material(s3d.box("cab_roof", 1520, 1560, 80), *ORANGE), y=-240, z=2160)
    parts.extend([cab_floor, cab_roof])

    for side, sx in [("left", -1), ("right", 1)]:
        pillar_f = s3d.at(s3d.material(s3d.box(f"cab_pillar_f_{side}", 60, 60, 880), *ORANGE), x=sx * 710, y=-960, z=1280)
        pillar_r = s3d.at(s3d.material(s3d.box(f"cab_pillar_r_{side}", 60, 60, 880), *ORANGE), x=sx * 710, y=480, z=1280)
        side_glass = s3d.at(s3d.material(s3d.box(f"cab_side_glass_{side}", 20, 1400, 820), *GLASS), x=sx * 710, y=-240, z=1310)
        parts.extend([pillar_f, pillar_r, side_glass])

    rear_wall = s3d.at(s3d.material(s3d.box("cab_rear_wall", 1400, 40, 880), *GLASS), y=480, z=1280)
    front_glass = s3d.at(
        s3d.material(s3d.box("windshield_glass", 1400, 24, 880), *GLASS),
        y=-960,
        z=1280,
        rx=-12,
    )
    parts.extend([rear_wall, front_glass])

    # Front steel snow blade + push arms
    blade = s3d.at(s3d.material(s3d.box("snow_blade", WIDTH, 120, 620), *STEEL), y=-2180, z=0)
    parts.append(blade)
    for side, sx in [("left", -1), ("right", 1)]:
        arm = s3d.at(s3d.material(s3d.box(f"blade_arm_{side}", 80, 420, 80), *STEEL), x=sx * 640, y=-1920, z=420)
        parts.append(arm)

    # Rear groomer tilling drum
    with s3d.facets(12):
        drum = s3d.at(
            s3d.material(s3d.cylinder("rear_groomer_drum", 480, 1680), *STEEL),
            x=-840,
            y=1960,
            z=240,
            ry=90,
        )
        parts.append(drum)

    # Roof beacon light
    beacon = s3d.at(s3d.material(s3d.box("roof_beacon", 160, 120, 80), *LIGHT), y=-240, z=2240)
    parts.append(beacon)

    return s3d.assembly("offroad_tracked_snowcat", *parts)
