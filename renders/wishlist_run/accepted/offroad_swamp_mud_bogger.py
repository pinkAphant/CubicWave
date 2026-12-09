"""Lifted mud-bogger pickup with rollbar stacks and paddle-lug tires."""
import sand3d as s3d

BODY = ("painted_metal", "#683C82")
CHROME = ("chrome", "#CFD6DC")
TIRE = ("rubber", "#1E2024")
STEEL = ("steel", "#2A2E34")
GLASS = ("glass", "#263C4C")
LIGHT = ("light", "#F5E6B8")

WHEEL_D = 920
WHEEL_W = 320
AXLE_Y_FRONT = 1480
AXLE_Y_REAR = -1420
TRACK_X = 980


def _tire(name, x, y, z):
    with s3d.facets(14):
        tire = s3d.at(s3d.material(s3d.cylinder(name, WHEEL_D, WHEEL_W), *TIRE), ry=90, x=x - WHEEL_W // 2, y=y, z=z + WHEEL_D // 2)
    with s3d.facets(8):
        hub = s3d.at(s3d.material(s3d.cylinder(f"{name}_hub", 420, WHEEL_W + 20), *CHROME), ry=90, x=x - WHEEL_W // 2 - 10, y=y, z=z + WHEEL_D // 2)
    return [tire, hub]


def build():
    parts = []
    # Tall leaf-spring lift blocks and chassis rails
    parts.append(s3d.at(s3d.material(s3d.box("lift_blocks", 1800, 3200, 180), *STEEL), z=220))
    parts.append(s3d.at(s3d.material(s3d.box("chassis_rails", 1600, 4200, 120), *STEEL), z=400))

    # Short-bed pickup body
    parts.append(s3d.at(s3d.material(s3d.box("hood", 1840, 1520, 620), *BODY), y=1280, z=520))
    parts.append(s3d.at(s3d.material(s3d.box("cab_lower", 1880, 1480, 680), *BODY), y=-220, z=520))
    parts.append(s3d.at(s3d.material(s3d.box("cab_roof", 1720, 1320, 520), *BODY), y=-220, z=1200))
    parts.append(s3d.at(s3d.material(s3d.box("windshield", 1560, 40, 420), *GLASS), y=520, z=1240))
    parts.append(s3d.at(s3d.material(s3d.box("bed_floor", 1880, 1420, 120), *BODY), y=-1620, z=520))
    parts.append(s3d.at(s3d.material(s3d.box("bed_wall_l", 120, 1420, 520), *BODY), x=-880, y=-1620, z=640))
    parts.append(s3d.at(s3d.material(s3d.box("bed_wall_r", 120, 1420, 520), *BODY), x=880, y=-1620, z=640))
    parts.append(s3d.at(s3d.material(s3d.box("bed_tailgate", 1880, 120, 520), *BODY), y=-2300, z=640))
    parts.append(s3d.at(s3d.material(s3d.box("front_bumper", 1960, 180, 220), *CHROME), y=2120, z=420))
    parts.append(s3d.at(s3d.material(s3d.box("tow_hook_l", 80, 160, 120), *CHROME), x=-620, y=2220, z=440))
    parts.append(s3d.at(s3d.material(s3d.box("tow_hook_r", 80, 160, 120), *CHROME), x=620, y=2220, z=440))
    parts.append(s3d.at(s3d.material(s3d.box("headlight_l", 220, 80, 180), *LIGHT), x=-640, y=2050, z=820))
    parts.append(s3d.at(s3d.material(s3d.box("headlight_r", 220, 80, 180), *LIGHT), x=640, y=2050, z=820))

    # Chrome rollbar stacks behind cab
    with s3d.facets(8):
        for sx in (-760, 760):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"rollbar_{sx}", 110, 1180), *CHROME), x=sx, y=-960, z=1160))

    # Four oversized paddle-lug tires
    for sx in (-TRACK_X, TRACK_X):
        parts.extend(_tire(f"tire_f_{sx}", sx, AXLE_Y_FRONT, 0))
        parts.extend(_tire(f"tire_r_{sx}", sx, AXLE_Y_REAR, 0))

    return s3d.assembly("offroad_swamp_mud_bogger", *parts)
