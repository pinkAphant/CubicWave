"""Retro-futuristic lunar rover buggy with twin mesh seats and dish antenna."""
import sand3d as s3d

ALU = ("aluminium", "#C8D0D6")
FABRIC = ("fabric", "#D8D4C8")
STEEL = ("steel", "#687078")
TIRE = ("rubber", "#22252A")

WHEEL_D = 680
WHEEL_W = 220
AXLE_Y_FRONT = 980
AXLE_Y_REAR = -980
TRACK_X = 770


def _make_wheel(name, x_pos, y_pos):
    with s3d.facets(12):
        tire = s3d.at(
            s3d.material(s3d.tube(f"{name}_tire", WHEEL_D, WHEEL_D - 160, WHEEL_W), *TIRE),
            x=x_pos - WHEEL_W // 2,
            y=y_pos,
            z=WHEEL_D // 2,
            ry=90,
        )
        hub = s3d.at(
            s3d.material(s3d.cylinder(f"{name}_hub", 220, WHEEL_W + 16), *STEEL),
            x=x_pos - WHEEL_W // 2 - 8,
            y=y_pos,
            z=WHEEL_D // 2,
            ry=90,
        )
    return s3d.group(name, tire, hub)


def build():
    parts = []

    # Folding spaceframe chassis rails (z=180..240)
    for side, sx in [("left", -340), ("right", 340)]:
        rail = s3d.at(s3d.material(s3d.box(f"chassis_rail_{side}", 44, 2920, 60), *ALU), x=sx, y=0, z=180)
        parts.append(rail)

    cross_f = s3d.at(s3d.material(s3d.box("chassis_cross_front", 680, 44, 60), *ALU), x=0, y=AXLE_Y_FRONT, z=180)
    cross_r = s3d.at(s3d.material(s3d.box("chassis_cross_rear", 680, 44, 60), *ALU), x=0, y=AXLE_Y_REAR, z=180)
    parts.extend([cross_f, cross_r])

    # Four wire-mesh steel wheels
    for tag, sx, sy in [
        ("fl", -TRACK_X, AXLE_Y_FRONT),
        ("fr", TRACK_X, AXLE_Y_FRONT),
        ("rl", -TRACK_X, AXLE_Y_REAR),
        ("rr", TRACK_X, AXLE_Y_REAR),
    ]:
        parts.append(_make_wheel(f"wheel_{tag}", sx, sy))

    # Twin fabric mesh seats
    for side, sx in [("left", -220), ("right", 220)]:
        seat_base = s3d.at(s3d.material(s3d.box(f"seat_base_{side}", 380, 380, 60), *FABRIC), x=sx, y=-120, z=240)
        seat_back = s3d.at(s3d.material(s3d.box(f"seat_back_{side}", 380, 60, 460), *FABRIC), x=sx, y=-320, z=280)
        parts.extend([seat_base, seat_back])

    # Forward parabolic dish antenna on front nose
    with s3d.facets(12):
        mast = s3d.at(s3d.material(s3d.cylinder("antenna_mast", 36, 420), *ALU), x=0, y=1280, z=240)
        dish = s3d.at(s3d.material(s3d.cone("parabolic_dish", 360, 140, d2=80), *ALU), x=0, y=1280, z=660)
        parts.extend([mast, dish])

    return s3d.assembly("offroad_lunar_rover_buggy", *parts)
