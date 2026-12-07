"""3-spoke deep-dish aftermarket sport steering wheel with red top stripe and yellow horn."""
import math
import sand3d as s3d

RUBBER = ("rubber", "#1E2024")
RED_LEATHER = ("leather", "#C82D28")
ALU = ("aluminium", "#C8D0D8")
STEEL = ("steel", "#2A2E34")
YELLOW = ("plastic", "#E5B832")


def build():
    parts = []
    # torus at y=-43 spans y=-77..-24; hub at y=+43 (h=80) spans y=-37..+43 -> total Y = 120 mm
    with s3d.facets(16):
        rim = s3d.at(
            s3d.material(s3d.torus("sport_wheel_rim", 326, 34), *RUBBER),
            y=-43, z=180, rx=90,
        )
        parts.append(rim)

    stripe = s3d.at(
        s3d.material(s3d.box("red_top_stripe", 22, 38, 38), *RED_LEATHER),
        y=-43, z=322,
    )
    parts.append(stripe)

    with s3d.facets(8):
        hub = s3d.at(
            s3d.material(s3d.cylinder("dish_boss_hub", 104, 80), *STEEL),
            y=43, z=180, rx=90,
        )
        horn = s3d.at(
            s3d.material(s3d.cylinder("yellow_horn_button", 58, 16), *YELLOW),
            y=-30, z=180, rx=90,
        )
        parts.extend([hub, horn])

    # 3 spokes spanning from hub (r=42) to rim (r=163) at y=-36 (-49..-23)
    for i, deg in enumerate((-15, 195, 270)):
        rad = math.radians(deg)
        sx = round(100 * math.cos(rad))
        sz = 180 + round(100 * math.sin(rad))
        parts.append(
            s3d.at(
                s3d.material(s3d.box(f"alu_spoke_{i}", 134, 26, 32), *ALU),
                x=sx, y=-36, z=sz, ry=-deg,
            )
        )

    return s3d.assembly("garage_steering_wheel_sport", *parts)
