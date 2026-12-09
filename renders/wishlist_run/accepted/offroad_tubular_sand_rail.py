"""Tubular-frame desert sand rail buggy with twin bucket seats and rear flat-four."""
import sand3d as s3d

STEEL = ("steel", "#D84424")
SEAT_BLK = ("plastic", "#26282C")
ALU = ("aluminium", "#C4CCD2")
RUBBER = ("rubber", "#1E2024")
CHROME = ("chrome", "#DCE2E8")

WHEEL_D = 620
WHEEL_W = 220
AXLE_Z = WHEEL_D // 2


def _wheel(name, x, y):
    with s3d.facets(12):
        tire = s3d.at(s3d.material(s3d.cylinder(f"{name}_tire", WHEEL_D, WHEEL_W), *RUBBER),
                      x=x - WHEEL_W // 2, y=y, z=AXLE_Z, ry=90)
        rim = s3d.at(s3d.material(s3d.cylinder(f"{name}_rim", 340, WHEEL_W + 20), *CHROME),
                     x=x - WHEEL_W // 2 - 10, y=y, z=AXLE_Z, ry=90)
    return [tire, rim]


def build():
    parts = []
    # Exposed tubular chassis rails (z = 180..240)
    for sx in (-520, 520):
        parts.append(s3d.at(s3d.material(s3d.box(f"chassis_rail_{sx}", 56, 2200, 60), *STEEL), x=sx, z=180))
    parts.append(s3d.at(s3d.material(s3d.box("chassis_cross_f", 1100, 60, 60), *STEEL), y=-900, z=180))
    parts.append(s3d.at(s3d.material(s3d.box("chassis_cross_r", 1100, 60, 60), *STEEL), y=900, z=180))

    # Wide paddle rear tires + narrow front tires
    for sx in (-760, 760):
        parts += _wheel(f"wheel_f_{sx}", sx, -1080)
    for sx in (-820, 820):
        parts += _wheel(f"wheel_r_{sx}", sx, 920)

    # Roll cage uprights + top hoop (z = 240..1420)
    for sx in (-520, 520):
        parts.append(s3d.at(s3d.material(s3d.box(f"cage_f_{sx}", 48, 48, 1180), *STEEL), x=sx, y=-620, z=240))
        parts.append(s3d.at(s3d.material(s3d.box(f"cage_r_{sx}", 48, 48, 1180), *STEEL), x=sx, y=680, z=240))
        parts.append(s3d.at(s3d.material(s3d.box(f"cage_side_{sx}", 48, 1300, 48), *STEEL), x=sx, y=30, z=1372))
    parts.append(s3d.at(s3d.material(s3d.box("cage_top_f", 1088, 48, 48), *STEEL), y=-620, z=1372))
    parts.append(s3d.at(s3d.material(s3d.box("cage_top_r", 1088, 48, 48), *STEEL), y=680, z=1372))

    # Twin bucket seats
    for sx in (-260, 260):
        parts.append(s3d.at(s3d.material(s3d.box(f"seat_base_{sx}", 420, 420, 120), *SEAT_BLK), x=sx, y=120, z=240))
        parts.append(s3d.at(s3d.material(s3d.box(f"seat_back_{sx}", 420, 100, 560), *SEAT_BLK), x=sx, y=360, z=360))

    # Rear-mounted flat-four engine + exhaust
    parts.append(s3d.at(s3d.material(s3d.box("engine_block", 460, 420, 320), *ALU), y=760, z=240))
    parts.append(s3d.at(s3d.material(s3d.box("exhaust_pipe", 60, 620, 60), *CHROME), x=320, y=620, z=320))

    # Front steering column + nose cone
    parts.append(s3d.at(s3d.material(s3d.box("steering_col", 60, 60, 480), *STEEL), y=-520, z=240))
    parts.append(s3d.at(s3d.material(s3d.wedge("nose_cone", 420, 360, 220), *STEEL), y=-1020, z=240))

    return s3d.assembly("offroad_tubular_sand_rail", *parts)
