"""4-spoke heavy utility truck steering wheel with padded central horn pad."""
import math
import sand3d as s3d

RUBBER = ("rubber", "#22252A")
PLASTIC = ("plastic", "#2C3036")


def build():
    parts = []
    # rim spans y=-84..-46; rear_boss spans y=-18..+46 -> total Y = 130 mm
    with s3d.facets(16):
        rim = s3d.at(
            s3d.material(s3d.torus("truck_wheel_rim", 402, 38), *RUBBER),
            y=-46, z=220, rx=90,
        )
        parts.append(rim)

    horn_pad = s3d.at(
        s3d.material(s3d.box("central_horn_pad", 156, 36, 108), *PLASTIC),
        y=-26, z=166,
    )
    rear_boss = s3d.at(
        s3d.material(s3d.box("steering_column_boss", 92, 64, 92), *RUBBER),
        y=14, z=174,
    )
    parts.extend([horn_pad, rear_boss])

    for i, deg in enumerate((30, 150, 210, 330)):
        rad = math.radians(deg)
        sx = round(128 * math.cos(rad))
        sz = 220 + round(128 * math.sin(rad))
        parts.append(
            s3d.at(
                s3d.material(s3d.box(f"truck_spoke_{i}", 168, 28, 36), *PLASTIC),
                x=sx, y=-42, z=sz, ry=-deg,
            )
        )

    return s3d.assembly("garage_steering_wheel_truck", *parts)
