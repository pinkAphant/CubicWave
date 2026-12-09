"""1980s box-body emergency ambulance with rear door hinge."""
import sand3d as s3d

CREAM = ("painted_metal", "#EAE8E0")
RED = ("painted_metal", "#C82824")
STROBE = ("light", "#FF3428")
TIRE = ("rubber", "#1E2024")
STEEL = ("steel", "#2A2E34")
GLASS = ("glass", "#283C4A")
CHROME = ("chrome", "#C8D0D8")


def build():
    parts = []
    # Four rubber tires (d=680, z=0..680)
    with s3d.facets(14):
        for i, (wx, wy) in enumerate(((-960, -1480), (960, -1480), (-960, 1480), (960, 1480))):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"tire_{i}", 680, 260), *TIRE), x=wx - 130, y=wy, z=340, ry=90))

    # Box-body lower chassis (z=240..1240)
    parts.append(s3d.at(s3d.material(s3d.box("lower_body", 2040, 5420, 1000), *CREAM), z=240))
    # Box-body upper cabin (z=1240..2460)
    parts.append(s3d.at(s3d.material(s3d.box("upper_cabin", 2040, 5420, 1220), *CREAM), z=1240))
    # Red side stripe (z=1140..1340)
    parts.append(s3d.at(s3d.material(s3d.box("side_stripe", 2180, 5440, 200), *RED), z=1140))
    # Side equipment lockers
    for i, ly in enumerate((-1200, -200, 800)):
        parts.append(s3d.at(s3d.material(s3d.box(f"locker_{i}", 40, 680, 480), *STEEL), x=1020, y=ly, z=620))

    # Front windshield & side windows
    parts.append(s3d.at(s3d.material(s3d.box("windshield", 1760, 40, 680), *GLASS), y=-2710, z=1520))
    for i, wx in enumerate((-1020, 1020)):
        parts.append(s3d.at(s3d.material(s3d.box(f"side_win_{i}", 40, 1400, 620), *GLASS), x=wx, y=-1600, z=1520))

    # Front bumper & grille
    parts.append(s3d.at(s3d.material(s3d.box("front_bumper", 2100, 180, 220), *STEEL), y=-2780, z=240))
    parts.append(s3d.at(s3d.material(s3d.box("front_grille", 1100, 40, 360), *CHROME), y=-2720, z=680))

    # Rear step bumper
    parts.append(s3d.at(s3d.material(s3d.box("rear_bumper", 2100, 180, 160), *STEEL), y=2780, z=240))

    # Roof perimeter strobes
    for i, (sx, sy) in enumerate(((-820, -2200), (820, -2200), (-820, 2200), (820, 2200))):
        parts.append(s3d.at(s3d.material(s3d.box(f"strobe_{i}", 220, 160, 120), *STROBE), x=sx, y=sy, z=2340))

    # Hinged rear door
    door = s3d.at(s3d.material(s3d.box("rear_door", 1840, 60, 1120), *CREAM), y=2710, z=1260)
    door_win = s3d.at(s3d.material(s3d.box("rear_door_win", 1400, 40, 480), *GLASS), y=2710, z=1720)
    door_grp = s3d.group("rear_door_group", door, door_win)
    parts.append(s3d.joint("rear_door_hinge", door_grp, on=s3d.bbox(parts[5], "+X-Z"), kind="revolute", axis="Z", range=(0, 105)))

    return s3d.assembly("roadtrip_vintage_ambulance", *parts)
