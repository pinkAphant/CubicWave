"""Drained-pool shallow corner with four curved entry stairs, waterline and grab rail."""
import math
import sand3d as s3d

WIDTH, DEPTH, HEIGHT = 3000, 3000, 1500
CONCRETE = ("concrete", "#d6d2c6")
COBALT = ("ceramic", "#0077e6")
CHROME = ("chrome", "#ccd4dc")


def build():
    body = s3d.material(s3d.at(s3d.box("pool_corner_concrete_body", 2960, 2960, HEIGHT), x=20, y=20), *CONCRETE)
    with s3d.facets(12):
        cutters = []
        for i, (radius, bottom) in enumerate(((450, 300), (750, 600), (1050, 900), (1350, 1200), (1500, 1500))):
            profile = s3d.poly([(0, bottom), (radius, bottom), (radius, 1900), (0, 1900)])
            cutters.append(s3d.at(s3d.revolve(f"stepped_corner_cavity_cutter_{i}", profile), x=1500, y=1500))
        body = s3d.cut(body, *cutters)
        parts = [body]
        tile = s3d.material(s3d.at(s3d.box("cobalt_waterline_tile_mosaic", 3000, 40, 110), y=-1480, z=1320), *COBALT)
        parts.append(tile)
        points = []
        for i in range(9):
            a = math.radians(180 + 90 * i / 8)
            points.append((1500 + round(1470 * math.cos(a)), 1500 + round(1470 * math.sin(a)), 1470))
        parts.append(s3d.material(s3d.wire("pool_bullnose_coping", points, 60), *CONCRETE))
        rail_points = [(-1460, 700, 1200), (-1460, 700, 1470), (-1460, 400, 1470), (-1460, 400, 1200)]
        parts.append(s3d.material(s3d.wire("bent_chrome_pool_grab_handrail", rail_points, 60), *CHROME))
    return s3d.assembly("c12_skate_bowl_pool_stairs_3x3", *parts)
