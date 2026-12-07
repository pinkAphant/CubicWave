"""Arched brushed-brass wall mirror, 600x36x980 mm."""
import math
import sand3d as s3d

WIDTH = 600
HEIGHT = 980
DEPTH = 36
RIM = 24
RADIUS = 300
SPRING = 680
BRASS = ("brass", "#CEA03D")
GLASS = ("glass", "#D6E4EC")


def _arch(width, straight, facets):
    r = width / 2
    pts = [(-r, 0), (r, 0), (r, straight)]
    for i in range(1, facets + 1):
        a = math.pi * i / facets
        pts.append((round(r * math.cos(a)), round(straight + r * math.sin(a))))
    return s3d.poly(pts)


def build():
    with s3d.facets(14):
        rim = s3d.extrude("brass_arch_rim", _arch(WIDTH, SPRING, 14), DEPTH)
        cutter = s3d.at(s3d.extrude("arch_cavity_tool", _arch(552, 656, 14), DEPTH + 20), z=-10)
        rim = s3d.cut(rim, cutter)
        rim = s3d.material(rim, *BRASS)
        glass = s3d.material(s3d.extrude("mirror_glass", _arch(552, 656, 14), 12), *GLASS)
    rim = s3d.at(rim, y=18, rx=90)
    glass = s3d.at(glass, y=0, z=24, rx=90)
    return s3d.assembly("mirror_wall_arched_brass", rim, glass)
