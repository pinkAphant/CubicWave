"""Acrylic open-front sticky-note cube dispenser with pastel memo stack."""
import sand3d as s3d

WIDTH = 92
DEPTH = 92
HEIGHT = 86
WALL = 10
GLASS = ("glass", "#E6F4FA")
MEMO = ("fabric", "#F5E668")


def build():
    base = s3d.at(s3d.material(s3d.box("dispenser_base", WIDTH, DEPTH, WALL), *GLASS), z=0)
    back = s3d.at(s3d.material(s3d.box("dispenser_back", WIDTH, WALL, HEIGHT - WALL), *GLASS), y=41, z=WALL)
    left = s3d.at(s3d.material(s3d.box("dispenser_left", WALL, DEPTH - WALL, HEIGHT - WALL), *GLASS), x=-41, y=-5, z=WALL)
    right = s3d.at(s3d.material(s3d.box("dispenser_right", WALL, DEPTH - WALL, HEIGHT - WALL), *GLASS), x=41, y=-5, z=WALL)
    top = s3d.at(s3d.material(s3d.box("dispenser_top", WIDTH, DEPTH, WALL), *GLASS), z=HEIGHT - WALL)
    memo = s3d.at(s3d.material(s3d.box("pastel_memo_stack", 70, 70, 56), *MEMO), y=1, z=WALL)
    return s3d.assembly("sticky_note_cube_holder", base, back, left, right, top, memo)
