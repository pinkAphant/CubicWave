"""Outer convex ninety-degree deep-bowl transfer hip with mitered chrome coping."""
import math
import sand3d as s3d

W, D, H = 3000, 3000, 2400
FLOOR_Z, R = 200, 1800
LIP = 300
SEGMENTS = 16
CONCRETE = ("concrete", "#d6d2c6")
CHROME = ("chrome", "#c8d0d8")

PIECE_META = {"colliderMode": "trimesh"}


def _curve():
    pts = []
    for i in range(SEGMENTS + 1):
        a = math.radians(90 * i / SEGMENTS)
        pts.append((-1500 + round(R * math.sin(a)), FLOOR_Z + round(R * (1 - math.cos(a)))))
    return pts


def build():
    curve = _curve()
    yz = [(-1500, 0), (1500, 0), (1500, H), (LIP, H), (LIP, FLOOR_Z + R)] + list(reversed(curve[:-1]))
    wing_y = s3d.at(s3d.extrude("deep_hip_y_transition", s3d.poly([(-z, y) for y, z in yz]), W), ry=90, x=-W // 2)
    xz = [(x, z) for x, z in curve]
    xz_profile = [(-1500, 0), (1500, 0), (1500, H), (LIP, H), (LIP, FLOOR_Z + R)] + list(reversed(xz[:-1]))
    wing_x = s3d.at(s3d.extrude("deep_hip_x_transition", s3d.poly(xz_profile), D), rx=90, y=D // 2)
    body = s3d.material(s3d.intersect(wing_y, wing_x), *CONCRETE)
    with s3d.facets(12):
        coping_y = s3d.material(s3d.wire("mitered_hip_coping_y_run", [(-1500, 300, 2370), (300, 300, 2370)], 60), *CHROME)
        coping_x = s3d.material(s3d.wire("mitered_hip_coping_x_run", [(300, 300, 2370), (300, -1500, 2370)], 60), *CHROME)
    return s3d.assembly("c12_skate_deep_bowl_hip_3x3", body, coping_y, coping_x)
