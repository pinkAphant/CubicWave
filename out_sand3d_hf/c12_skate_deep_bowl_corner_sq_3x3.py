"""Ninety-degree competition bowl inside corner with R1800 transition and pool coping."""
import math
import sand3d as s3d

WIDTH, DEPTH, HEIGHT = 3000, 3000, 2400
RADIUS, FLOOR = 1800, 200
CONCRETE = ("concrete", "#d6d2c6")
COBALT = ("ceramic", "#0077e6")
CHROME = ("chrome", "#c8d0d8")


def build():
    body = s3d.material(s3d.at(s3d.box("square_concrete_bowl_body", 2960, 2960, HEIGHT), x=20, y=20), *CONCRETE)
    profile = [(0, FLOOR)]
    for i in range(1, 17):
        a = math.radians(90 * i / 16)
        profile.append((round(RADIUS * math.sin(a)), FLOOR + round(RADIUS * (1 - math.cos(a)))))
    profile += [(RADIUS, 2800), (0, 2800)]
    with s3d.facets(16):
        cavity = s3d.revolve("joined_perpendicular_transition_cavity", s3d.poly(profile))
        body = s3d.cut(body, s3d.at(cavity, x=1500, y=1500))
        band_front = s3d.material(s3d.at(s3d.box("continuous_l_cobalt_tile_band_front", 3000, 40, 120), y=-1480, z=2200), *COBALT)
        band_left = s3d.material(s3d.at(s3d.box("continuous_l_cobalt_tile_band_left", 40, 2960, 120), x=-1480, y=20, z=2200), *COBALT)
        points = []
        for i in range(13):
            a = math.radians(180 + 90 * i / 12)
            points.append((1500 + round(1770 * math.cos(a)), 1500 + round(1770 * math.sin(a)), 2370))
        coping = s3d.material(s3d.wire("continuous_bullnose_pool_coping", points, 60), *CHROME)
    return s3d.assembly("c12_skate_deep_bowl_corner_sq_3x3", body, band_front, band_left, coping)
