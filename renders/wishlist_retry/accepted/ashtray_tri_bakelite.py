"""Mid-century triangular bakelite ashtray with three rounded corner rests."""
import sand3d as s3d

WIDTH = 140
DEPTH = 138
HEIGHT = 38
WALL = 12
FLOOR = 10
ORANGE = ("plastic", "#d68428")


def build():
    outer = s3d.extrude("triangular_bakelite_body", s3d.poly([(-70, -69), (70, -69), (0, 69)]), HEIGHT)
    cavity = s3d.at(s3d.extrude("triangular_cavity_tool", s3d.poly([(-52, -51), (52, -51), (0, 43)]), HEIGHT - FLOOR), z=FLOOR)
    body = s3d.material(s3d.cut(outer, cavity), *ORANGE)

    rests = []
    for i, (x, y) in enumerate(((-52, -51), (52, -51), (0, 43))):
        rest = s3d.at(s3d.material(s3d.box(f"rounded_corner_rest_{i}", 30, 30, 10), *ORANGE), x=x, y=y, z=24)
        rests.append(rest)
    return s3d.assembly("ashtray_tri_bakelite", body, *rests)
