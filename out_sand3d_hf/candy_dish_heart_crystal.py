"""Open heart-shaped cut-crystal trinket dish."""
import math
import sand3d as s3d

WIDTH, DEPTH, HEIGHT = 146, 138, 64
BASE_T, WALL_T = 10, 12
GLASS = ("glass", "#F2E6EE")


def heart_points(inset=0):
    raw = []
    for i in range(24):
        t = 2 * math.pi * i / 24
        x = 16 * math.sin(t) ** 3
        y = 13 * math.cos(t) - 5 * math.cos(2 * t) - 2 * math.cos(3 * t) - math.cos(4 * t)
        raw.append((x, y))
    xmin, xmax = min(x for x, y in raw), max(x for x, y in raw)
    ymin, ymax = min(y for x, y in raw), max(y for x, y in raw)
    pts = [(round((x - (xmin + xmax) / 2) * WIDTH / (xmax - xmin)),
            round((y - (ymin + ymax) / 2) * DEPTH / (ymax - ymin))) for x, y in raw]
    cx = sum(p[0] for p in pts) / len(pts)
    cy = sum(p[1] for p in pts) / len(pts)
    sx = (WIDTH / 2 - inset) / (WIDTH / 2)
    sy = (DEPTH / 2 - inset) / (DEPTH / 2)
    return [(round(cx + (x - cx) * sx), round(cy + (y - cy) * sy)) for x, y in pts]


def build():
    outer = s3d.extrude("heart_crystal_dish", s3d.poly(heart_points()), HEIGHT)
    cavity = s3d.at(s3d.extrude("heart_cavity_tool", s3d.poly(heart_points(WALL_T)), HEIGHT), z=BASE_T)
    dish = s3d.cut(outer, cavity)
    return s3d.assembly("candy_dish_heart_crystal", s3d.material(dish, *GLASS))
