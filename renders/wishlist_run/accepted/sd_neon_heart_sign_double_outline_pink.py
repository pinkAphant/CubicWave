"""Double-heart neon wall sign with clear backing plate."""
import sand3d as s3d

WIDTH = 560
DEPTH = 60
HEIGHT = 520
GLASS = ("glass", "#DCECF2")
OUTER = ("light", "#FF3B8D")
INNER = ("light", "#FF98C4")

HEART = [(0, -220), (-120, -100), (-220, 20), (-220, 130),
         (-170, 200), (-90, 200), (0, 120), (90, 200),
         (170, 200), (220, 130), (220, 20), (120, -100)]


def heart_points(scale=1.0):
    return [(x * scale, z * scale) for x, z in HEART]


def build():
    plate = s3d.at(s3d.extrude("clear_contoured_backing_plate", s3d.poly(heart_points(1.0)), 12),
                   y=12, z=260, rx=90)
    plate = s3d.material(plate, *GLASS)
    outer = s3d.at(s3d.extrude("outer_pink_neon_heart_tube", s3d.poly(heart_points(1.0)), 18),
                   y=22, z=260, rx=90)
    inner = s3d.at(s3d.extrude("inner_blush_neon_heart_tube", s3d.poly(heart_points(0.62)), 18),
                   y=40, z=260, rx=90)
    parts = [plate, s3d.material(outer, *OUTER), s3d.material(inner, *INNER)]
    for i, (x, z) in enumerate([(-180, 150), (180, 150), (-180, -150), (180, -150)]):
        parts.append(s3d.material(s3d.at(s3d.box(f"glass_standoff_{i}", 24, 24, 24), x=x, y=0, z=z + 260), *GLASS))
    return s3d.assembly("sd_neon_heart_sign_double_outline_pink", *parts)
