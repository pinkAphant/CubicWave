"""Catherby open-slat ventilated fish transport crate (820x560x540mm)."""
import sand3d as s3d

PANEL_MAT = ('pine', '#A88250')
FRAME_MAT = ('oak', '#7D5934')
TRIM_MAT = ('water', '#4FA6CC')


def build():
    parts = []
    # Bottom skids seated at z=0
    for i, sy in enumerate((-1, 1)):
        skid = s3d.at(s3d.box("crate_skid_%d" % i, 820, 74, 48), y=sy * 216, z=0)
        parts.append(s3d.material(skid, *FRAME_MAT))
    floor = s3d.at(s3d.box("slat_floor", 800, 540, 34), z=48)
    parts.append(s3d.material(floor, *PANEL_MAT))
    for i, (sx, sy) in enumerate(((-1, -1), (1, -1), (-1, 1), (1, 1))):
        post = s3d.at(s3d.box("slat_post_%d" % i, 54, 54, 492), x=sx * 382, y=sy * 252, z=48)
        parts.append(s3d.material(post, *FRAME_MAT))
    for i, rz in enumerate((90, 270, 450)):
        sf = s3d.at(s3d.box("slat_f_%d" % i, 820, 24, 72), y=-268, z=rz)
        sb = s3d.at(s3d.box("slat_b_%d" % i, 820, 24, 72), y=268, z=rz)
        sl = s3d.at(s3d.box("slat_l_%d" % i, 24, 560, 72), x=-398, z=rz)
        sr = s3d.at(s3d.box("slat_r_%d" % i, 24, 560, 72), x=398, z=rz)
        parts.extend([s3d.material(sf, *PANEL_MAT), s3d.material(sb, *PANEL_MAT), s3d.material(sl, *PANEL_MAT), s3d.material(sr, *PANEL_MAT)])
    return s3d.assembly("crate_catherby_fish", *parts)
