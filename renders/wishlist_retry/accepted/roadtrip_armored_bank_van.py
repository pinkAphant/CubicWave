"""Armored cash-transport van with ramming bumper, gun ports, and hinged rear door."""
import sand3d as s3d

ARMOR = ("painted_metal", "#323A44")
STEEL = ("steel", "#222528")
GLASS = ("glass", "#B8D4DC")
TIRE = ("rubber", "#1E2024")
HUB = ("painted_metal", "#2A2E34")
HEADLAMP = ("light", "#F5E6B8")

WHEEL_D = 760
AXLE_Y_FRONT = -1520
AXLE_Y_REAR = 1520
TRACK_X = 980


def _hull():
    body = s3d.material(s3d.box("van_hull", 2120, 5640, 1820), *ARMOR)
    cab_cut = s3d.at(s3d.box("cab_cut", 1960, 1600, 1080), y=-2220, z=740)
    body = s3d.cut(body, cab_cut)
    body = s3d.at(body, z=340)
    return body


def _wheel(name, x, y):
    with s3d.facets(14):
        tire = s3d.material(s3d.cylinder(name, WHEEL_D, 240), *TIRE)
        hub = s3d.material(s3d.cylinder(f"{name}_hub", 420, 260), *HUB)
    tire = s3d.at(tire, x=x - 120, y=y, z=WHEEL_D // 2, ry=90)
    hub = s3d.at(hub, x=x - 130, y=y, z=WHEEL_D // 2, ry=90)
    return [tire, hub]


def build():
    parts = [_hull()]

    # Slit gun ports on sides
    for sx in (-1, 1):
        for py in (-400, 400, 1200):
            port = s3d.material(s3d.box(f"gun_port_{sx}_{py}", 24, 340, 80), *GLASS)
            port = s3d.at(port, x=sx * 1064, y=py, z=1420)
            parts.append(port)

    # Heavy ramming bumper
    bumper = s3d.material(s3d.box("ramming_bumper", 2280, 220, 260), *STEEL)
    bumper = s3d.at(bumper, y=-2830, z=220)
    parts.append(bumper)

    # Roof vent turret
    vent = s3d.material(s3d.box("roof_vent_turret", 420, 420, 160), *STEEL)
    vent = s3d.at(vent, y=600, z=2160)
    parts.append(vent)

    # Front headlights & grille
    for sx in (-1, 1):
        hl = s3d.material(s3d.box(f"headlamp_{sx}", 220, 60, 140), *HEADLAMP)
        hl = s3d.at(hl, x=sx * 760, y=-2824, z=920)
        parts.append(hl)
    grille = s3d.material(s3d.box("front_grille", 840, 40, 320), *STEEL)
    grille = s3d.at(grille, y=-2824, z=740)
    parts.append(grille)

    # Wheels
    for sx in (-1, 1):
        parts.extend(_wheel(f"wheel_f_{sx}", sx * TRACK_X, AXLE_Y_FRONT))
        parts.extend(_wheel(f"wheel_r_{sx}", sx * TRACK_X, AXLE_Y_REAR))

    # Hinged rear door
    door = s3d.material(s3d.box("rear_door", 1040, 60, 1640), *ARMOR)
    door = s3d.at(door, y=2840, z=380)
    door_grp = s3d.group("rear_door_group", door)
    s3d.joint("rear_door_hinge", door_grp, on=s3d.bbox(parts[0], "+X+Y"), axis="Z", range=(0, 110))
    parts.append(door_grp)

    return s3d.assembly("roadtrip_armored_bank_van", *parts)
