"""utility_lawn_riding_mower — 1140x1820x1120 mm riding lawn tractor mower seated at z=0."""
import sand3d as s3d

GREEN = ("painted_metal", "#286E38")
STEEL = ("steel", "#383C42")
SEAT = ("plastic", "#E4B424")
RUBBER = ("rubber", "#1E2024")
CHROME = ("chrome", "#D8DEE6")


def build():
    parts = []
    # underslung rotary cutting deck (z=40..140)
    deck = s3d.at(s3d.material(s3d.box("cutting_deck", 620, 1180, 100), *STEEL), z=40)
    parts.append(deck)
    # four turf tires, facets(12)
    with s3d.facets(12):
        for sx in (-1, 1):
            for sy in (-1, 1):
                d = 420 if sy < 0 else 340
                w = 120 if sy < 0 else 100
                x = sx * (570 - w / 2)
                y = -560 if sy < 0 else 520
                tire = s3d.at(s3d.material(s3d.cylinder(f"tire_{sx}_{sy}", d, w), *RUBBER),
                              x=x, y=y, z=d / 2, ry=90)
                parts.append(tire)
    # green hood + fenders (z=140..620)
    hood = s3d.at(s3d.material(s3d.box("hood", 520, 760, 480), *GREEN), y=-520, z=140)
    parts.append(hood)
    for sx in (-1, 1):
        fender = s3d.at(s3d.material(s3d.box(f"fender_{sx}", 100, 420, 120), *GREEN),
                        x=sx * 520, y=-560, z=210)
        parts.append(fender)
    # rear fenders over rear tires
    for sx in (-1, 1):
        rf = s3d.at(s3d.material(s3d.box(f"rear_fender_{sx}", 100, 380, 100), *GREEN),
                    x=sx * 520, y=520, z=170)
        parts.append(rf)
    # operator platform + high-back seat (top z=1000)
    platform = s3d.at(s3d.material(s3d.box("operator_platform", 560, 520, 60), *STEEL), y=180, z=140)
    parts.append(platform)
    seat_base = s3d.at(s3d.material(s3d.box("seat_base", 460, 420, 120), *SEAT), y=220, z=200)
    seat_back = s3d.at(s3d.material(s3d.box("seat_back", 460, 110, 680), *SEAT), y=400, z=320)
    parts.extend([seat_base, seat_back])
    # steering column + wheel on revolute joint
    column = s3d.at(s3d.material(s3d.box("steering_column", 60, 60, 420), *STEEL), y=-120, z=620)
    parts.append(column)
    with s3d.facets(12):
        wheel = s3d.at(s3d.material(s3d.torus("steer_wheel", 240, 30), *RUBBER), y=-120, z=1040)
    parts.append(wheel)
    s3d.joint("steer_wheel", wheel, on=s3d.bbox(column, "+Z"), kind="revolute", axis="Z", range=(-90, 90))
    return s3d.assembly("utility_lawn_riding_mower", *parts)
