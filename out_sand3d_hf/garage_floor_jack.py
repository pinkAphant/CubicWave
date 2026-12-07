"""Low-profile rolling 3-ton hydraulic garage floor jack with pivoting lifting arm and saddle."""
import sand3d as s3d

CRIMSON = ("painted_metal", "#C82A24")
STEEL = ("brushed_steel", "#B8BEC6")
DARK_STEEL = ("steel", "#262A30")
RUBBER = ("rubber", "#1C1E22")

W, D, H = 380, 740, 1180


def build():
    parts = []
    # Two broad front steel rollers (d=90, w=54) at y=-325, z=45
    with s3d.facets(10):
        front_axle = s3d.at(s3d.material(s3d.cylinder("front_roller_axle", 22, 376), *STEEL), x=-188, y=-325, z=45, ry=90)
        roller_l = s3d.at(s3d.material(s3d.cylinder("front_roller_left", 90, 54), *DARK_STEEL), x=-180, y=-325, z=45, ry=90)
        roller_r = s3d.at(s3d.material(s3d.cylinder("front_roller_right", 90, 54), *DARK_STEEL), x=126, y=-325, z=45, ry=90)
        parts.extend([front_axle, roller_l, roller_r])

        # 2 rear swivel casters (d=72, w=36) at y=282, z=36
        for side, cx in (("left", -156), ("right", 156)):
            fork = s3d.at(s3d.material(s3d.box(f"rear_caster_fork_{side}", 44, 48, 56), *DARK_STEEL), x=cx, y=282, z=36)
            wheel = s3d.at(
                s3d.material(s3d.cylinder(f"rear_caster_wheel_{side}", 72, 36), *DARK_STEEL),
                x=cx - 18, y=282, z=36, ry=90,
            )
            parts.extend([fork, wheel])

    # Twin thick crimson side chassis plates (20 mm thick, 720 mm long, 130 mm tall at z=24..154)
    for side, sx in (("left", -116), ("right", 116)):
        plate = s3d.at(s3d.material(s3d.box(f"chassis_side_plate_{side}", 20, 700, 130), *CRIMSON), x=sx, y=-10, z=24)
        parts.append(plate)

    # Crossbars & hydraulic cylinder block inside chassis
    rear_cross = s3d.at(s3d.material(s3d.box("rear_chassis_crossbar", 280, 96, 76), *CRIMSON), x=0, y=260, z=68)
    hyd_block = s3d.at(s3d.material(s3d.box("hydraulic_pump_block", 120, 220, 86), *DARK_STEEL), x=0, y=120, z=48)
    pivot_pin = s3d.at(s3d.material(s3d.box("arm_pivot_crossbar", 216, 36, 36), *STEEL), x=0, y=130, z=118)
    parts.extend([rear_cross, hyd_block, pivot_pin])

    # Long angled brushed_steel pump handle rising to z=1180 with black rubber grip sleeve
    with s3d.facets(8):
        handle_yoke = s3d.at(s3d.material(s3d.box("handle_socket_yoke", 56, 56, 72), *DARK_STEEL), x=0, y=282, z=132, rx=-8)
        handle_shaft = s3d.at(
            s3d.material(s3d.cylinder("pump_handle_shaft", 28, 760), *STEEL),
            x=0, y=282, z=185, rx=-4,
        )
        handle_grip = s3d.at(
            s3d.material(s3d.cylinder("pump_handle_grip", 34, 240), *RUBBER),
            x=0, y=335, z=940, rx=-4,
        )
        parts.extend([handle_yoke, handle_shaft, handle_grip])

    # Real pivoting steel hydraulic lifting arm + rubber-padded saddle dish on `jack_arm_hinge`
    lift_arm = s3d.at(s3d.material(s3d.box("hydraulic_lifting_arm", 104, 340, 44), *CRIMSON), x=0, y=-40, z=118)
    with s3d.facets(12):
        saddle_cup = s3d.at(
            s3d.material(s3d.cylinder("lifting_saddle_dish", 120, 24), *DARK_STEEL),
            x=0, y=-190, z=158,
        )
        saddle_pad = s3d.at(
            s3d.material(s3d.cylinder("saddle_rubber_pad", 112, 12), *RUBBER),
            x=0, y=-190, z=180,
        )

    arm_group = s3d.group("jack_lifting_arm_group", lift_arm, saddle_cup, saddle_pad)

    arm_hinge = s3d.joint(
        "jack_arm_hinge",
        arm_group,
        on=s3d.bbox(pivot_pin, "-Y"),
        kind="revolute",
        axis="X",
        range=(0, 48),
    )
    parts.append(arm_hinge)

    return s3d.assembly("garage_floor_jack", *parts)
