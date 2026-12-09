"""Oversized monster truck with 1600 mm chevron-tread tires and rollbar lights."""
import sand3d as s3d

BODY_RED = ("painted_metal", "#B82424")
FRAME_DARK = ("steel", "#383C42")
TIRE = ("rubber", "#1E2024")
CHROME = ("chrome", "#CFD6DC")
GLASS = ("glass", "#263848")
LIGHT = ("light", "#FFE49A")

WHEEL_D = 1600
WHEEL_W = 480
AXLE_X = 1240
AXLE_Y = 1720


def _tire(name, cx, cy):
    with s3d.facets(14):
        tire = s3d.at(s3d.material(s3d.cylinder(name, WHEEL_D, WHEEL_W), *TIRE), x=cx - WHEEL_W // 2, y=cy, z=WHEEL_D // 2, ry=90)
    return tire


def build():
    parts = []
    # Tube ladder frame seated at z=0
    for sx in (-1, 1):
        parts.append(s3d.at(s3d.material(s3d.box(f"frame_rail_{sx}", 90, 4800, 120), *FRAME_DARK), x=sx * 480, z=240))
    for sy in (-1, 1):
        parts.append(s3d.at(s3d.material(s3d.box(f"frame_cross_{sy}", 1040, 90, 100), *FRAME_DARK), y=sy * AXLE_Y, z=240))

    # Four oversized 1600 mm tires + chrome rims
    for sx in (-1, 1):
        for sy in (-1, 1):
            cx = sx * AXLE_X
            cy = sy * AXLE_Y
            parts.append(_tire(f"tire_{sx}_{sy}", cx, cy))
            with s3d.facets(14):
                rim = s3d.at(s3d.material(s3d.cylinder(f"rim_{sx}_{sy}", 820, WHEEL_W + 20), *CHROME), x=cx - WHEEL_W // 2 - 10, y=cy, z=WHEEL_D // 2, ry=90)
            parts.append(rim)

    # Pickup cab + bed shell perched on frame
    parts.append(s3d.at(s3d.material(s3d.box("truck_chassis", 1840, 5080, 480), *BODY_RED), z=620))
    parts.append(s3d.at(s3d.material(s3d.box("hood", 1720, 1680, 520), *BODY_RED), y=-1620, z=1100))
    parts.append(s3d.at(s3d.material(s3d.box("cab_lower", 1760, 1560, 620), *BODY_RED), y=120, z=1100))
    parts.append(s3d.at(s3d.material(s3d.box("cab_glass", 1620, 1380, 560), *GLASS), y=120, z=1720))
    parts.append(s3d.at(s3d.material(s3d.box("cab_roof", 1680, 1440, 80), *BODY_RED), y=120, z=2280))
    parts.append(s3d.at(s3d.material(s3d.box("bed_floor", 1760, 1640, 120), *BODY_RED), y=1660, z=1100))
    parts.append(s3d.at(s3d.material(s3d.box("bed_wall_l", 100, 1640, 480), *BODY_RED), x=-830, y=1660, z=1220))
    parts.append(s3d.at(s3d.material(s3d.box("bed_wall_r", 100, 1640, 480), *BODY_RED), x=830, y=1660, z=1220))
    parts.append(s3d.at(s3d.material(s3d.box("bed_wall_rear", 1760, 100, 480), *BODY_RED), y=2430, z=1220))
    parts.append(s3d.at(s3d.material(s3d.box("front_bumper", 1920, 160, 220), *FRAME_DARK), y=-2540, z=680))

    # Chrome rollbar + roof lights reaching z=3120
    for sx in (-1, 1):
        parts.append(s3d.at(s3d.material(s3d.box(f"rollbar_post_{sx}", 60, 60, 760), *CHROME), x=sx * 760, y=820, z=2360))
    parts.append(s3d.at(s3d.material(s3d.box("rollbar_top", 1580, 60, 60), *CHROME), y=820, z=3060))
    for lx in (-540, -180, 180, 540):
        parts.append(s3d.at(s3d.material(s3d.box(f"roof_light_{lx}", 140, 80, 140), *LIGHT), x=lx, y=780, z=2980))

    return s3d.assembly("offroad_monster_crusher_truck", *parts)
