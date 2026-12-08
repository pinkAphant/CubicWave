"""Low open sixteen-ray starburst bowl with prismatic glass base."""
import math
import sand3d as s3d

DIAMETER, HEIGHT = 180, 72
BASE_T, WALL_T = 12, 12
GLASS = ("glass", "#E8F2F6")


def star(diameter, inset=0):
    pts = []
    for i in range(32):
        a = 2 * math.pi * i / 32
        r = diameter / 2 - inset - (22 if i % 2 else 0)
        pts.append((round(r * math.cos(a)), round(r * math.sin(a))))
    return pts


def build():
    with s3d.facets(16):
        host = s3d.extrude("sixteen_point_starburst_bowl", s3d.poly(star(DIAMETER)), HEIGHT)
        cavity = s3d.at(s3d.extrude("open_starburst_cavity", s3d.poly(star(DIAMETER, WALL_T)), HEIGHT), z=BASE_T)
        bowl = s3d.cut(host, cavity)
    return s3d.assembly("candy_dish_starburst_open", s3d.material(bowl, *GLASS))
