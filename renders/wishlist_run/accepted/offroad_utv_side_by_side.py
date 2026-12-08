"""Sport UTV side-by-side off-roader with ROPS cage, twin seats, and knobby tires."""
import sand3d as s3d

BODY_RED = ("painted_metal", "#C83428")
STEEL = ("steel", "#26282C")
RUBBER = ("rubber", "#1E2024")
SEAT_BLK = ("leather", "#222428")
LIGHT = ("light", "#FFE88A")

WHEEL_D = 620
WHEEL_W = 220


def build():
    parts = []
    # 4 knobby tires + steel rims (outer width 1620 mm)
    with s3d.facets(12):
        for sx in (-1, 1):
            for wy in (-980, 980):
                wx = sx * 690
                parts.append(s3d.at(s3d.material(s3d.cylinder(f"tire_{sx}_{wy}", WHEEL_D, WHEEL_W), *RUBBER), x=wx - WHEEL_W // 2, y=wy, z=WHEEL_D // 2, ry=90))
                parts.append(s3d.at(s3d.material(s3d.cylinder(f"rim_{sx}_{wy}", 340, WHEEL_W + 16), *STEEL), x=wx - WHEEL_W // 2 - 8, y=wy, z=WHEEL_D // 2, ry=90))

    # Central chassis spine + front nose hood + rear dump bed
    parts.append(s3d.at(s3d.material(s3d.box("chassis_spine", 480, 2840, 140), *STEEL), z=220))
    parts.append(s3d.at(s3d.material(s3d.box("front_hood", 720, 760, 320), *BODY_RED), y=-1080, z=340))
    parts.append(s3d.at(s3d.material(s3d.box("rear_dump_bed", 860, 780, 360), *BODY_RED), y=1060, z=340))
    parts.append(s3d.at(s3d.material(s3d.box("front_bumper", 1120, 120, 120), *STEEL), y=-1460, z=260))

    # Cockpit floor tub + twin bucket seats
    parts.append(s3d.at(s3d.material(s3d.box("cockpit_tub", 1080, 1040, 120), *STEEL), y=40, z=340))
    for sx in (-1, 1):
        parts.append(s3d.at(s3d.material(s3d.box(f"seat_cushion_{sx}", 420, 440, 120), *SEAT_BLK), x=sx * 280, y=120, z=460))
        parts.append(s3d.at(s3d.material(s3d.box(f"seat_back_{sx}", 420, 120, 520), *SEAT_BLK), x=sx * 280, y=340, z=580))

    # Steel ROPS roll cage (top at z=1780) + roof light bar
    for sx in (-1, 1):
        parts.append(s3d.at(s3d.material(s3d.box(f"rops_front_{sx}", 56, 56, 1320), *STEEL), x=sx * 520, y=-420, z=460))
        parts.append(s3d.at(s3d.material(s3d.box(f"rops_rear_{sx}", 56, 56, 1320), *STEEL), x=sx * 520, y=520, z=460))
        parts.append(s3d.at(s3d.material(s3d.box(f"rops_side_{sx}", 56, 940, 56), *STEEL), x=sx * 520, y=50, z=1724))
    parts.append(s3d.at(s3d.material(s3d.box("rops_front_bar", 1096, 56, 56), *STEEL), y=-420, z=1724))
    parts.append(s3d.at(s3d.material(s3d.box("roof_light_bar", 760, 80, 80), *LIGHT), y=-420, z=1700))

    return s3d.assembly("offroad_utv_side_by_side", *parts)
