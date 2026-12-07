"""Heavy asymmetric 2-post hydraulic automotive car lift with sliding lift carriages."""
import sand3d as s3d

COBALT = ("painted_metal", "#1F5AA6")
BLACK = ("rubber", "#1D1F22")
YELLOW = ("rubber", "#E8B820")
STEEL = ("steel", "#3A4048")
WHITE = ("plastic", "#ECEAE4")


def _carriage(side, cx):
    sleeve = s3d.at(s3d.material(s3d.box(f"carriage_{side}_sleeve", 320, 400, 380), *COBALT), x=cx, z=160)
    sign = -1 if side == "l" else 1
    arm_f = s3d.at(
        s3d.material(s3d.box(f"swing_arm_{side}_f", 420, 90, 80), *COBALT),
        x=cx - sign * 180, y=-340, z=172, rz=sign * 38,
    )
    arm_r = s3d.at(
        s3d.material(s3d.box(f"swing_arm_{side}_r", 420, 90, 80), *COBALT),
        x=cx - sign * 180, y=340, z=172, rz=-sign * 38,
    )
    with s3d.facets(10):
        pad_f = s3d.at(s3d.material(s3d.cylinder(f"lift_pad_{side}_f", 130, 44), *BLACK), x=cx - sign * 340, y=-488, z=250)
        pad_r = s3d.at(s3d.material(s3d.cylinder(f"lift_pad_{side}_r", 130, 44), *BLACK), x=cx - sign * 340, y=488, z=250)
    return s3d.group(f"lift_carriage_{side}_group", sleeve, arm_f, arm_r, pad_f, pad_r)


def build():
    parts = []
    for side, cx in [("l", -1420), ("r", 1420)]:
        plate = s3d.at(s3d.material(s3d.box(f"anchor_plate_{side}", 520, 520, 30), *COBALT), x=cx, z=0)
        col = s3d.at(s3d.material(s3d.box(f"h_column_{side}", 280, 360, 3560), *COBALT), x=cx, z=30)
        parts.extend([plate, col])

    crossbar = s3d.at(s3d.material(s3d.box("overhead_crossbar", 3080, 250, 140), *COBALT), z=3480)
    shutoff = s3d.at(s3d.material(s3d.box("yellow_shutoff_bar", 2800, 60, 40), *YELLOW), z=3440)
    parts.extend([crossbar, shutoff])

    with s3d.facets(10):
        motor = s3d.at(s3d.material(s3d.cylinder("hydraulic_motor", 140, 280), *STEEL), x=1600, y=0, z=1260)
        tank = s3d.at(s3d.material(s3d.cylinder("fluid_reservoir", 130, 340), *WHITE), x=1600, y=0, z=920)
        mount = s3d.at(s3d.material(s3d.box("pump_mount", 120, 160, 80), *STEEL), x=1560, y=0, z=1170)
        parts.extend([motor, tank, mount])

    car_l = _carriage("l", -1420)
    car_r = _carriage("r", 1420)
    s3d.joint("lift_carriage_l", car_l, on=s3d.bbox(parts[1], "+X-Z"), kind="prismatic", axis="Z", range=(0, 1850))
    s3d.joint("lift_carriage_r", car_r, on=s3d.bbox(parts[3], "-X-Z"), kind="prismatic", axis="Z", range=(0, 1850))

    return s3d.assembly("garage_car_lift_2post", *parts, car_l, car_r)
