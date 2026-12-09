"""Carnival dunk-tank water cage with hinged drop plank and spring target."""
import sand3d as s3d

STEEL = ("steel", "#1E2226")
WATER = ("glass", "#38BDF8")
RED = ("painted_metal", "#DC2626")
WHITE = ("painted_metal", "#F8FAFC")
WOOD = ("oak", "#C88A4A")

W, D, H = 1850, 1650, 2300


def build():
    parts = []
    # Base frame rails at z=0..60
    for i, sy in enumerate((-1, 1)):
        rail = s3d.at(s3d.material(s3d.box("base_rail_%d" % i, W, 60, 60), *STEEL), y=sy * (D // 2 - 30), z=0)
        parts.append(rail)
    for i, sx in enumerate((-1, 1)):
        cross = s3d.at(s3d.material(s3d.box("base_cross_%d" % i, 60, D - 120, 60), *STEEL), x=sx * (W // 2 - 30), z=0)
        parts.append(cross)

    # 500-gallon windowed water tank (1500 x 1100 x 900 at z=60..960)
    tank_outer = s3d.at(s3d.material(s3d.box("water_tank", 1500, 1100, 900), *WATER), z=60)
    parts.append(tank_outer)

    # Steel safety-mesh cage over tank (z=960..2300)
    for i, sx in enumerate((-1, 1)):
        for j, sy in enumerate((-1, 1)):
            post = s3d.at(s3d.material(s3d.box("cage_post_%d_%d" % (i, j), 44, 44, 1340), *STEEL), x=sx * 740, y=sy * 540, z=960)
            parts.append(post)

    # Top cage rails
    for i, sy in enumerate((-1, 1)):
        top_rail = s3d.at(s3d.material(s3d.box("top_rail_f_%d" % i, 1524, 40, 40), *STEEL), y=sy * 540, z=2260)
        parts.append(top_rail)
    for i, sx in enumerate((-1, 1)):
        top_rail = s3d.at(s3d.material(s3d.box("top_rail_s_%d" % i, 40, 1120, 40), *STEEL), x=sx * 740, z=2260)
        parts.append(top_rail)

    # Mid cage rails
    for i, sy in enumerate((-1, 1)):
        mid_rail = s3d.at(s3d.material(s3d.box("mid_rail_f_%d" % i, 1480, 32, 32), *STEEL), y=sy * 540, z=1600)
        parts.append(mid_rail)

    # Hinged drop plank seat (seat_drop)
    plank = s3d.at(s3d.material(s3d.box("drop_plank", 1400, 320, 44), *WOOD), y=-700, z=960)
    parts.append(s3d.joint("seat_drop", plank, on=s3d.bbox(tank_outer, "-Y+Z"), kind="revolute", axis="X", range=(0, 75)))

    # Spring-arm bullseye target on front-right post
    arm = s3d.at(s3d.material(s3d.box("target_spring_arm", 32, 220, 32), *STEEL), x=740, y=-640, z=1800)
    parts.append(arm)
    with s3d.facets(8):
        target = s3d.at(s3d.material(s3d.cylinder("bullseye_target", 260, 36), *RED), x=740, y=-740, z=1680, rx=90)
        parts.append(target)
        inner = s3d.at(s3d.material(s3d.cylinder("bullseye_center", 110, 44), *WHITE), x=740, y=-740, z=1755, rx=90)
        parts.append(inner)

    return s3d.assembly("fest_dunk_tank_carnival_cage", *parts)
