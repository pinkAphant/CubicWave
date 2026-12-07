"""Hexagonal glazed ceramic desk pen cup stuffed with pencils, markers, and steel ruler."""
import sand3d as s3d

CERAMIC = ("ceramic", "#3B6B8C")
PENCIL_YEL = ("plastic", "#F0C234")
ERASER_PINK = ("rubber", "#E8889A")
MARKER_RED = ("plastic", "#C8302A")
MARKER_BLK = ("plastic", "#202328")
RULER_STEEL = ("brushed_steel", "#C8CDD3")

W, D, H = 104, 104, 196


def build():
    parts = []
    with s3d.facets(6):
        cup_floor = s3d.at(s3d.material(s3d.cylinder("pen_cup_floor", 92, 14), *CERAMIC), z=0, rz=15)
        cup_wall = s3d.at(s3d.material(s3d.tube("pen_cup_hex_wall", 92, 70, 102), *CERAMIC), z=12, rz=15)
        parts.extend([cup_floor, cup_wall])

    with s3d.facets(6):
        p1 = s3d.at(s3d.material(s3d.cylinder("yellow_pencil_1", 10, 148), *PENCIL_YEL), x=-6, y=8, z=10, rx=21, ry=-2)
        e1 = s3d.at(s3d.material(s3d.cylinder("pencil_eraser_1", 10, 16), *ERASER_PINK), x=-11, y=-45, z=148, rx=21, ry=-2)
        p2 = s3d.at(s3d.material(s3d.cylinder("yellow_pencil_2", 10, 148), *PENCIL_YEL), x=0, y=0, z=10, rx=4, ry=4)
        e2 = s3d.at(s3d.material(s3d.cylinder("pencil_eraser_2", 10, 16), *ERASER_PINK), x=10, y=-10, z=156, rx=4, ry=4)

        m_red = s3d.at(s3d.material(s3d.cylinder("red_marker", 14, 148), *MARKER_RED), x=-10, y=4, z=10, rx=2, ry=-14)
        m_blk = s3d.at(s3d.material(s3d.cylinder("black_marker", 14, 154), *MARKER_BLK), x=4, y=-8, z=10, rx=-20, ry=2)
        parts.extend([p1, e1, p2, e2, m_red, m_blk])

    ruler = s3d.at(
        s3d.material(s3d.box("steel_desk_ruler", 28, 10, 188), *RULER_STEEL),
        x=6, y=-4, z=10, rx=-2, ry=9,
    )
    parts.append(ruler)

    return s3d.assembly("desk_pen_cup_filled", *parts)
