"""Equilateral 60-degree deep skate bowl corner with curved concrete, tile and coping."""
import math
import sand3d as s3d

SIDE, DEPTH, HEIGHT = 3000, 2598, 2400
RADIUS, FLOOR, VERTICAL = 1800, 200, 400
CONCRETE = ("concrete", "#d6d2c6")
COBALT = ("ceramic", "#0077e6")
CHROME = ("chrome", "#c8d0d8")


def build():
    triangle = s3d.poly([(-1500, -1259), (1500, -1259), (0, 1299)])
    body = s3d.material(s3d.extrude("equilateral_concrete_bowl_body", triangle, HEIGHT), *CONCRETE)
    transition = [(0, FLOOR)]
    for i in range(1, 17):
        a = math.radians(90 * i / 16)
        transition.append((round(RADIUS * math.sin(a)), FLOOR + round(RADIUS * (1 - math.cos(a)))))
    transition += [(RADIUS, 2800), (0, 2800)]
    with s3d.facets(16):
        cavity = s3d.revolve("sixteen_segment_bowl_cavity", s3d.poly(transition))
        body = s3d.cut(body, s3d.at(cavity, y=1299))
        band = s3d.material(s3d.at(s3d.box("cobalt_sixty_degree_tile_band", 3000, 40, 120), y=-1279, z=2200), *COBALT)
        coping_points = []
        for i in range(9):
            a = math.radians(240 + 60 * i / 8)
            coping_points.append((round(RADIUS * math.cos(a)), 1299 + round(RADIUS * math.sin(a)), 2370))
        coping = s3d.material(s3d.wire("sixty_mm_tubular_grind_coping", coping_points, 60), *CHROME)
    return s3d.assembly("c12_skate_deep_bowl_corner_tri_3m", body, band, coping)
