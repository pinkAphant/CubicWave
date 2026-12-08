import math
import sand3d as s3d

WIDTH, DEPTH, HEIGHT = 380, 35, 360
ACRYLIC = ("glass", "#181a1e")
PINK = ("light", "#ec4899")
RED = ("light", "#ef4444")


def heart_points(width, height, n=16):
    raw = []
    for i in range(n):
        t = 2 * math.pi * i / n
        raw.append((16 * math.sin(t)**3, 13*math.cos(t)-5*math.cos(2*t)-2*math.cos(3*t)-math.cos(4*t)))
    xmin, xmax = min(x for x, y in raw), max(x for x, y in raw)
    ymin, ymax = min(y for x, y in raw), max(y for x, y in raw)
    return [(round(x*width/(xmax-xmin)), round(y*height/(ymax-ymin))) for x, y in raw]


def heart_tube(name, width, height, depth, material):
    outer = s3d.extrude(name, s3d.poly(heart_points(width, height)), depth)
    cutter = s3d.at(s3d.extrude(name+"_void", s3d.poly(heart_points(width-24, height-24)), depth+4), z=-2)
    return s3d.material(s3d.cut(outer, cutter), *material)


def build():
    back = s3d.at(s3d.material(s3d.box("clear_acrylic_backing", 380, 12, 360), *ACRYLIC), z=-160)
    outer = s3d.at(heart_tube("outer_pink_neon_heart", 340, 310, 12, PINK), y=-6, z=24, rx=90)
    inner = s3d.at(heart_tube("inner_red_neon_heart", 230, 205, 12, RED), y=-17, z=74, rx=90)
    return s3d.assembly("val_neon_heart_wall_sign", back, outer, inner)
