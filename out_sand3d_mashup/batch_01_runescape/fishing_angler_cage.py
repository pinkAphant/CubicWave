"""Piscarilius deep-sea steel-ribbed anglerfish trap (820x580x520mm)."""
import sand3d as s3d

FRAME_MAT = ('steel', '#484F58')
ROPE_MAT = ('oak', '#734F2D')
ACCENT_MAT = ('brass', '#C99F42')


def build():
    parts = []
    # Box creel corner posts and top/bottom frames
    for i, (sx, sy) in enumerate(((-1, -1), (1, -1), (-1, 1), (1, 1))):
        p = s3d.at(s3d.box("creel_post_%d" % i, 44, 44, 520), x=sx * 386, y=sy * 266, z=0)
        parts.append(s3d.material(p, *FRAME_MAT))
    for i, rz in enumerate((20, 260, 476)):
        r1 = s3d.at(s3d.box("creel_slat_f_%d" % i, 820, 28, 36), y=-274, z=rz)
        r2 = s3d.at(s3d.box("creel_slat_b_%d" % i, 820, 28, 36), y=274, z=rz)
        parts.extend([s3d.material(r1, *FRAME_MAT), s3d.material(r2, *FRAME_MAT)])
    floor = s3d.at(s3d.box("creel_floor", 780, 540, 28), z=0)
    lid = s3d.at(s3d.box("creel_lid", 790, 550, 28), z=492)
    funnel = s3d.at(s3d.cone("creel_entry", 210, 170, 88), x=400, z=260, ry=-90)
    parts.extend([s3d.material(floor, *FRAME_MAT), s3d.material(lid, *FRAME_MAT), s3d.material(funnel, *ACCENT_MAT)])
    return s3d.assembly("fishing_angler_cage", *parts)
