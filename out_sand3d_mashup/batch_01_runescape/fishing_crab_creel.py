"""Fremennik slatted box crab creel with stone ballast (720x540x440mm)."""
import sand3d as s3d

FRAME_MAT = ('pine', '#9C7546')
ROPE_MAT = ('rock', '#60646B')
ACCENT_MAT = ('fabric', '#BFA87E')


def build():
    parts = []
    # Box creel corner posts and top/bottom frames
    for i, (sx, sy) in enumerate(((-1, -1), (1, -1), (-1, 1), (1, 1))):
        p = s3d.at(s3d.box("creel_post_%d" % i, 44, 44, 440), x=sx * 336, y=sy * 246, z=0)
        parts.append(s3d.material(p, *FRAME_MAT))
    for i, rz in enumerate((20, 220, 396)):
        r1 = s3d.at(s3d.box("creel_slat_f_%d" % i, 720, 28, 36), y=-254, z=rz)
        r2 = s3d.at(s3d.box("creel_slat_b_%d" % i, 720, 28, 36), y=254, z=rz)
        parts.extend([s3d.material(r1, *FRAME_MAT), s3d.material(r2, *FRAME_MAT)])
    floor = s3d.at(s3d.box("creel_floor", 680, 500, 28), z=0)
    lid = s3d.at(s3d.box("creel_lid", 690, 510, 28), z=412)
    funnel = s3d.at(s3d.cone("creel_entry", 210, 170, 88), x=350, z=220, ry=-90)
    parts.extend([s3d.material(floor, *FRAME_MAT), s3d.material(lid, *FRAME_MAT), s3d.material(funnel, *ACCENT_MAT)])
    return s3d.assembly("fishing_crab_creel", *parts)
