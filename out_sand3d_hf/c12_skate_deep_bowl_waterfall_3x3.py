"""Smooth S-curved concrete waterfall linking shallow and deep bowl floor datums."""
import sand3d as s3d

W, D, H = 3000, 3000, 1100
DEEP_Z = 200
SEGMENTS = 24
CONCRETE = ("concrete", "#d6d2c6")

PIECE_META = {"colliderMode": "trimesh"}


def _bezier(t):
    u = 1.0 - t
    y = u ** 3 * -1500 + 3 * u * u * t * -500 + 3 * u * t * t * 500 + t ** 3 * 1500
    z = u ** 3 * 1100 + 3 * u * u * t * 1100 + 3 * u * t * t * 200 + t ** 3 * 200
    return round(y), round(z)


def build():
    curve = [_bezier(i / SEGMENTS) for i in range(SEGMENTS + 1)]
    yz = curve + [(1500, 0), (-1500, 0)]
    waterfall = s3d.at(s3d.extrude("swept_s_curve_waterfall_concrete", s3d.poly([(-z, y) for y, z in yz]), W), ry=90, x=-W // 2)
    return s3d.assembly("c12_skate_deep_bowl_waterfall_3x3", s3d.material(waterfall, *CONCRETE))
