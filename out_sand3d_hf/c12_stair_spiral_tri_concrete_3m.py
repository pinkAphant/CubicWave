"""Monolithic concrete bunker spiral stair on an equilateral-triangle tile."""
import math
import sand3d as s3d

CONCRETE = ("concrete", "#888782")
TREAD = ("concrete", "#96958f")
STEEL = ("steel", "#383d44")
N, RISE = 15, 200
R_OUT, R_IN = 800, 175


def _p(r, deg, z=0):
    a = math.radians(deg)
    return (round(r * math.cos(a)), round(r * math.sin(a)), round(z))


def build():
    parts = []
    base = [(-1500, -866), (1500, -866), (0, 1732)]
    parts.append(s3d.material(s3d.extrude("triangle_foundation", s3d.poly(base), 40), *CONCRETE))
    with s3d.facets(12):
        parts.append(s3d.material(s3d.at(s3d.cylinder("heavy_center_core", 360, 2920), z=40), *CONCRETE))
    rail_points = []
    for k in range(N):
        a0 = -150 - 16 * k
        a1 = a0 - 16
        wedge = [_p(R_IN, a0)[:2], _p(R_OUT, a0)[:2], _p(R_OUT, (a0 + a1) / 2)[:2],
                 _p(R_OUT, a1)[:2], _p(R_IN, a1)[:2]]
        top = 200 * (k + 1)
        tread = s3d.extrude(f"cantilever_chamfered_tread_{k:02d}", s3d.poly(wedge), 65)
        parts.append(s3d.material(s3d.at(tread, z=top - 65), *TREAD))
        foot = _p(R_OUT - 35, (a0 + a1) / 2, top - 10)
        head = _p(R_OUT - 35, (a0 + a1) / 2, 1000 + 1950 * k / 14)
        post = s3d.at(s3d.box(f"grab_rail_post_{k:02d}", 28, 28, head[2] - foot[2]), x=foot[0], y=foot[1], z=foot[2])
        parts.append(s3d.material(post, *STEEL))
        rail_points.append(head)
    parts.append(s3d.material(s3d.wire("outer_pipe_grab_rail", rail_points, 52), *STEEL))
    return s3d.assembly("c12_stair_spiral_tri_concrete_3m", *parts)
