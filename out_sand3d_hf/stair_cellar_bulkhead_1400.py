"""stair_cellar_bulkhead_1400: 1400x2200x1500 exterior cast concrete open cellar stair trench.

Twin 150 mm thick stepped concrete wing walls flanking 8 deep concrete treads
(187/188 rise x 250 going, 1100 clear width) with a bottom sump trench drain slot.
Open aperture (no doors) — nests beneath a hinged bulkhead hood.
"""
import sand3d as s3d

CONCRETE = ("concrete", "#838582")

# Stepped tread tops descending from grade (y=+1100) toward the sump (y=-1100).
TOPS = [1312, 1125, 937, 750, 562, 375, 188, 20]

# Wing wall side profile in (world y, world z): stepped top following the treads.
WALL_YZ = [
    (-1100, 0), (1100, 0), (1100, 1500),
    (850, 1500), (850, 1312), (600, 1312), (600, 1125), (350, 1125), (350, 937),
    (100, 937), (100, 750), (-150, 750), (-150, 562), (-400, 562), (-400, 375),
    (-650, 375), (-650, 188), (-900, 188), (-900, 200), (-1100, 200),
]


def _wing_wall(name):
    pts = [(-z, y) for (y, z) in WALL_YZ]
    return s3d.extrude(name, s3d.poly(pts), 150)


def build():
    parts = []

    # Twin stepped wing walls (150 thick, inner faces at x=+/-550).
    for i, wx in enumerate((-700, 550)):
        parts.append(s3d.material(
            s3d.at(_wing_wall(f"wing_wall_{i}"), ry=90, x=wx, y=0, z=0), *CONCRETE))

    # 8 deep concrete treads (solid blocks, 1100 clear width).
    for k in range(8):
        ty = 1100 - 125 - 250 * k
        parts.append(s3d.material(
            s3d.at(s3d.box(f"tread_{k}", 1100, 250, TOPS[k]), y=ty, z=0), *CONCRETE))

    # Bottom sump floor with a trench drain slot.
    sump = s3d.at(s3d.box("sump_floor", 1100, 200, 20), y=-1000, z=0)
    slot = s3d.at(s3d.box("drain_slot", 900, 100, 20), y=-1000, z=0)
    parts.append(s3d.material(s3d.cut(sump, slot), *CONCRETE))

    return s3d.assembly("stair_cellar_bulkhead_1400", *parts)
