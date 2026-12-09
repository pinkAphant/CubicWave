"""Spiked wasteland war-rig battle truck with cowcatcher plow and twin superchargers."""
import sand3d as s3d

STEEL = ("steel", "#464A4E")
CHROME = ("chrome", "#CFD6DC")
RUBBER = ("rubber", "#1E2024")
DARK = ("steel", "#222528")
LIGHT = ("light", "#FFE496")

WHEEL_D = 920
WHEEL_R = WHEEL_D // 2
AXLE_Y_FRONT = -1480
AXLE_Y_REAR = 1520
TRACK_X = 1020


def _tire(name, x_pos, y_pos):
    with s3d.facets(14):
        tire = s3d.at(s3d.material(s3d.cylinder(name, WHEEL_D, 320), *RUBBER), x=x_pos - 160, y=y_pos, z=WHEEL_R, ry=90)
        hub = s3d.at(s3d.material(s3d.cylinder(f"{name}_hub", 420, 340), *CHROME), x=x_pos - 170, y=y_pos, z=WHEEL_R, ry=90)
    return [tire, hub]


def build():
    parts = []
    # Armored chassis tub (z=340..860)
    parts.append(s3d.at(s3d.material(s3d.box("chassis_tub", 1840, 4600, 520), *STEEL), z=340))
    # Rear armored bed walls
    parts.append(s3d.at(s3d.material(s3d.box("bed_wall_l", 80, 2000, 480), *STEEL), x=-900, y=1200, z=860))
    parts.append(s3d.at(s3d.material(s3d.box("bed_wall_r", 80, 2000, 480), *STEEL), x=900, y=1200, z=860))
    parts.append(s3d.at(s3d.material(s3d.box("bed_wall_rear", 1880, 80, 480), *STEEL), y=2200, z=860))

    # Armored cab (z=860..1760)
    parts.append(s3d.at(s3d.material(s3d.box("cab_body", 1760, 1560, 900), *STEEL), y=-680, z=860))
    parts.append(s3d.at(s3d.material(s3d.box("cab_roof", 1820, 1620, 80), *DARK), y=-680, z=1760))
    parts.append(s3d.at(s3d.material(s3d.box("windshield", 1480, 40, 420), *DARK), y=-1470, z=1220))

    # Rear turret ring + mounted cannon barrel
    with s3d.facets(14):
        parts.append(s3d.at(s3d.material(s3d.cylinder("turret_ring", 960, 120), *DARK), y=1200, z=1340))
        parts.append(s3d.at(s3d.material(s3d.cylinder("turret_cannon", 140, 1400), *CHROME), y=1200, z=1460, rx=90))

    # Front cowcatcher V-plow (spans x=-1240..+1240 = 2480 mm)
    parts.append(s3d.at(s3d.material(s3d.box("plow_arm_l", 120, 680, 120), *CHROME), x=-1180, y=-2520, z=340, rz=-35))
    parts.append(s3d.at(s3d.material(s3d.box("plow_arm_r", 120, 680, 120), *CHROME), x=1180, y=-2520, z=340, rz=35))
    parts.append(s3d.at(s3d.material(s3d.box("plow_blade", 1680, 120, 560), *CHROME), y=-2820, z=280))

    # Twin chrome superchargers on hood
    parts.append(s3d.at(s3d.material(s3d.box("hood_supercharger", 420, 680, 260), *CHROME), y=-1860, z=860))
    parts.append(s3d.at(s3d.material(s3d.box("hood_intake", 320, 480, 120), *DARK), y=-1860, z=1120))

    # Headlights
    for sx in (-620, 620):
        parts.append(s3d.at(s3d.material(s3d.box(f"headlight_{sx}", 220, 80, 160), *LIGHT), x=sx, y=-2300, z=620))

    # 6 armored wheels (3 per side)
    for side, wx in (("l", -TRACK_X), ("r", TRACK_X)):
        parts.extend(_tire(f"wheel_f_{side}", wx, AXLE_Y_FRONT))
        parts.extend(_tire(f"wheel_m_{side}", wx, 120))
        parts.extend(_tire(f"wheel_r_{side}", wx, AXLE_Y_REAR))

    return s3d.assembly("offroad_wasteland_war_rig", *parts)
