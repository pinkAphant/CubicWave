"""Floor-pedestal cast-steel twin-wheel shop bench grinder with wheels, tool rests, and eye-shields."""
import sand3d as s3d

DARK_GREY = ("painted_metal", "#4A5058")
MOTOR_BLUE = ("painted_metal", "#284B78")
WHEEL_STONE = ("concrete", "#9A9E9C")
STEEL = ("brushed_steel", "#B8BEC6")
GLASS = ("glass", "#C8E4F0")

W, D, H = 480, 440, 1140


def build():
    parts = []
    with s3d.facets(12):
        # Heavy circular cast floor flange at z=0 .. 36 (d=440)
        flange = s3d.at(s3d.material(s3d.cylinder("cast_floor_flange", 440, 36), *DARK_GREY), z=0)
        col_base = s3d.at(s3d.material(s3d.cylinder("pedestal_column_lower", 118, 420), *DARK_GREY), z=36)
        col_upper = s3d.at(s3d.material(s3d.cylinder("pedestal_column_upper", 92, 460), *DARK_GREY), z=456)
        parts.extend([flange, col_base, col_upper])

    # Quench water cup tray on column front-right
    quench_tray = s3d.at(s3d.material(s3d.box("quench_water_tray", 130, 110, 48), *DARK_GREY), x=0, y=-92, z=700)
    top_plate = s3d.at(s3d.material(s3d.box("grinder_mount_plate", 240, 210, 24), *DARK_GREY), x=0, y=0, z=916)
    parts.extend([quench_tray, top_plate])

    # Cylindrical dark-blue motor body at z=940..1110 (center z=1025, d=170, w=220)
    with s3d.facets(12):
        motor = s3d.at(
            s3d.material(s3d.cylinder("grinder_motor_body", 170, 220), *MOTOR_BLUE),
            x=-110, y=0, z=1025, ry=90,
        )
        spindle = s3d.at(
            s3d.material(s3d.cylinder("grinder_spindle_shaft", 32, 460), *STEEL),
            x=-230, y=0, z=1025, ry=90,
        )
        parts.extend([motor, spindle])

    # Twin hooded abrasive concrete grinding wheels (d=200, w=32 mm, facets(14))
    with s3d.facets(14):
        for side, wx in (("left", -216), ("right", 184)):
            wheel = s3d.at(
                s3d.material(s3d.cylinder(f"grinding_wheel_{side}", 200, 32), *WHEEL_STONE),
                x=wx, y=0, z=1025, ry=90,
            )
            parts.append(wheel)

    # Wheel safety hoods, adjustable tool rests, and clear glass spark eye-shields
    for side, hx in (("left", -213), ("right", 213)):
        hood = s3d.at(
            s3d.material(s3d.box(f"wheel_guard_hood_{side}", 54, 175, 220), *DARK_GREY),
            x=hx, y=28, z=920,
        )
        rest = s3d.at(
            s3d.material(s3d.box(f"tool_rest_{side}", 54, 62, 16), *STEEL),
            x=hx, y=-132, z=1010,
        )
        rest_arm = s3d.at(
            s3d.material(s3d.box(f"tool_rest_bracket_{side}", 20, 74, 24), *DARK_GREY),
            x=hx, y=-80, z=992,
        )
        shield_arm = s3d.at(
            s3d.material(s3d.box(f"shield_bracket_{side}", 16, 76, 18), *STEEL),
            x=hx, y=-90, z=1116,
        )
        eye_shield = s3d.at(
            s3d.material(s3d.box(f"spark_eye_shield_{side}", 54, 76, 10), *GLASS),
            x=hx, y=-118, z=1112, rx=-28,
        )
        parts.extend([hood, rest, rest_arm, shield_arm, eye_shield])

    # Front power switch box
    sw_box = s3d.at(s3d.material(s3d.box("power_switch_box", 76, 36, 52), *DARK_GREY), x=0, y=-92, z=944)
    parts.append(sw_box)

    return s3d.assembly("garage_bench_grinder_stand", *parts)
