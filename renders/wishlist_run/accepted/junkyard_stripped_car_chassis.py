"""Stripped car ladder chassis on concrete blocks."""
import sand3d as s3d

STEEL = ("steel", "#5C4234")
CONCRETE = ("concrete", "#787A74")

W, L = 1740, 4280


def build():
    parts = []
    # Four concrete blocks at z=0..220
    with s3d.facets(10):
        for i, (bx, by) in enumerate(((-620, -1400), (620, -1400), (-620, 1400), (620, 1400))):
            parts.append(s3d.at(s3d.material(s3d.box(f"block_{i}", 260, 260, 220), *CONCRETE), x=bx, y=by, z=0))

    # Rusted steel ladder frame rails at z=220..320
    for i, rx in enumerate((-420, 420)):
        parts.append(s3d.at(s3d.material(s3d.box(f"rail_{i}", 90, L, 100), *STEEL), x=rx, z=220))

    # Crossmembers
    for i, cy in enumerate((-1600, -800, 0, 800, 1600)):
        parts.append(s3d.at(s3d.material(s3d.box(f"cross_{i}", 840, 80, 80), *STEEL), y=cy, z=240))

    # Front and rear axle housings
    with s3d.facets(10):
        for i, ay in enumerate((-1400, 1400)):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"axle_{i}", 90, 1560), *STEEL), x=-780, y=ay, z=265, ry=90))

    # Steering column
    parts.append(s3d.at(s3d.material(s3d.box("steering_col", 60, 60, 580), *STEEL), y=-600, z=320, rx=-20))

    return s3d.assembly("junkyard_stripped_car_chassis", *parts)
