"""c12_fire_escape_flight_3x3: steep 50-degree exterior steel fire-escape stair flight."""
import sand3d as s3d

IRON = ("steel", "#2b3036")
GRATE = ("steel", "#383e45")

ANG = 50.19  # atan2(3000, 2500)


def build():
    foot = s3d.material(
        s3d.at(s3d.box("foot_plate", 300, 1200, 40), x=-1350, z=0), *IRON)
    wall_plate = s3d.material(
        s3d.at(s3d.box("wall_mount_plate", 505, 1200, 200), x=1247, z=2800), *IRON)
    bracket = s3d.material(
        s3d.at(s3d.box("top_bracket", 200, 900, 60), x=950, z=2900), *IRON)

    stringers = [
        s3d.material(
            s3d.at(s3d.box(f"stringer_{i}", 3780, 60, 100), x=-213, y=sy, z=1452, ry=-ANG), *IRON)
        for i, sy in enumerate((-320, 320))
    ]

    treads = []
    for k in range(14):
        tx = -1411 + 178.6 * k
        tz = 214.3 * (k + 1) - 48
        treads.append(s3d.material(
            s3d.at(s3d.box(f"tread_{k}", 140, 720, 40), x=round(tx), z=round(tz)), *GRATE))

    rails = [
        s3d.material(
            s3d.at(s3d.box(f"handrail_{i}", 1900, 50, 50), x=-831, y=sy, z=1649, ry=-ANG), *IRON)
        for i, sy in enumerate((-330, 330))
    ]

    pickets = []
    n = 0
    for px in (-1350, -1000, -650, -300):
        str_top = 110 + 1.2 * (px + 1461)
        for sy in (-330, 330):
            pickets.append(s3d.material(
                s3d.at(s3d.box(f"picket_{n}", 30, 30, 810), x=px, y=sy, z=round(str_top - 10)),
                *IRON))
            n += 1

    return s3d.assembly(
        "c12_fire_escape_flight_3x3", foot, wall_plate, bracket, *stringers, *treads,
        *rails, *pickets)
