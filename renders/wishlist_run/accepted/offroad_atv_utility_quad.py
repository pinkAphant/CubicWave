"""4x4 utility ATV quad bike with wide fenders, cargo racks, and balloon tires."""
import sand3d as s3d

PLASTIC = ("plastic", "#3B5238")
STEEL = ("steel", "#282C30")
LEATHER = ("leather", "#222428")
RUBBER = ("rubber", "#1E2024")
ALU = ("aluminium", "#A8AEB4")

WHEEL_D = 560
TIRE_W = 220


def _wheel(name, x, y):
    with s3d.facets(12):
        tire = s3d.at(s3d.material(s3d.tube(f"{name}_tire", WHEEL_D, 280, TIRE_W), *RUBBER), x=x - TIRE_W // 2, y=y, z=WHEEL_D // 2, ry=90)
        rim = s3d.at(s3d.material(s3d.cylinder(f"{name}_rim", 284, TIRE_W - 20), *ALU), x=x - (TIRE_W - 20) // 2, y=y, z=WHEEL_D // 2, ry=90)
    return [tire, rim]


def build():
    parts = []
    # Four balloon tires (outer X = 1220 mm)
    for side, wx in [("left", -500), ("right", 500)]:
        for axle, wy in [("front", 720), ("rear", -720)]:
            parts.extend(_wheel(f"wheel_{side}_{axle}", wx, wy))

    # Central chassis spine & engine cowl (z = 220..560)
    spine = s3d.at(s3d.material(s3d.box("chassis_spine", 320, 1480, 180), *STEEL), x=0, y=0, z=240)
    engine_cowl = s3d.at(s3d.material(s3d.box("engine_cowl", 420, 620, 260), *PLASTIC), x=0, y=40, z=380)
    parts.extend([spine, engine_cowl])

    # Straddle leather seat (z = 620..720)
    seat = s3d.at(s3d.material(s3d.box("straddle_seat", 360, 560, 100), *LEATHER), x=0, y=-120, z=620)
    parts.append(seat)

    # Wide plastic fenders over all four wheels (z = 520..620)
    for side, fx in [("left", -500), ("right", 500)]:
        for axle, fy in [("front", 720), ("rear", -720)]:
            fender = s3d.at(s3d.material(s3d.box(f"fender_{side}_{axle}", 220, 580, 100), *PLASTIC), x=fx, y=fy, z=520)
            parts.append(fender)

    # Front & rear tubular steel cargo racks (z = 640..720)
    for rack_name, ry_pos in [("front", 720), ("rear", -720)]:
        rack_base = s3d.at(s3d.material(s3d.box(f"cargo_rack_{rack_name}", 440, 480, 24), *STEEL), x=0, y=ry_pos, z=640)
        rack_l = s3d.at(s3d.material(s3d.box(f"cargo_rack_{rack_name}_l", 24, 480, 56), *STEEL), x=-208, y=ry_pos, z=664)
        rack_r = s3d.at(s3d.material(s3d.box(f"cargo_rack_{rack_name}_r", 24, 480, 56), *STEEL), x=208, y=ry_pos, z=664)
        parts.extend([rack_base, rack_l, rack_r])

    # Handlebars & steering column (z = 640..1240)
    with s3d.facets(8):
        stem = s3d.at(s3d.material(s3d.cylinder("steering_column", 56, 560), *STEEL), x=0, y=340, z=640)
        bar = s3d.at(s3d.material(s3d.cylinder("handlebar", 36, 760), *STEEL), x=-380, y=340, z=1200, ry=90)
        parts.extend([stem, bar])
        for side, gx in [("left", -380), ("right", 380)]:
            grip = s3d.at(s3d.material(s3d.cylinder(f"handle_grip_{side}", 48, 140), *RUBBER), x=gx - 70 if gx < 0 else gx + 70, y=340, z=1200, ry=90)
            parts.append(grip)

    return s3d.assembly("offroad_atv_utility_quad", *parts)
