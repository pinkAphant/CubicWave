"""c12_stair_bsmt_open_pine_3x3: unfinished open-riser pine basement utility staircase."""
import sand3d as s3d

PINE = ("pine", "#c49b66")
STEEL = ("steel", "#8d949c")


def _stringer(name, y):
    pts = [(1490, 0), (1094, 0), (-1356, 2450), (-1356, 2990), (-1306, 2990)]
    for k in range(13, -1, -1):
        pts.append((1294 - 200 * k, 190 + 200 * k))
        pts.append((1494 - 200 * k if k else 1490, 190 + 200 * k))
    sol = s3d.extrude(name, s3d.poly(pts), 60, both=True)
    return s3d.at(sol, y=y, rx=90)


def build():
    stringers = [
        s3d.material(_stringer(f"stringer_{i}", sy), *PINE)
        for i, sy in enumerate((-465, 465))
    ]

    treads = []
    for k in range(15):
        treads.append(s3d.material(
            s3d.at(s3d.box(f"tread_{k}", 200, 1000, 45), x=1400 - 200 * k, z=155 + 200 * k),
            *PINE))

    landing = s3d.material(
        s3d.at(s3d.box("top_landing", 400, 3000, 200), x=-1296, z=2780), *PINE)

    rail = s3d.material(
        s3d.at(s3d.box("wall_handrail", 2600, 90, 45), y=545, z=1900, ry=45), *PINE)
    brackets = [
        s3d.material(
            s3d.at(s3d.box(f"rail_bracket_{i}", 40, 80, 340), x=bx, y=515, z=1580 - bx), *STEEL)
        for i, bx in enumerate((-700, 0, 700))
    ]

    return s3d.assembly(
        "c12_stair_bsmt_open_pine_3x3", *stringers, *treads, landing, rail, *brackets)
