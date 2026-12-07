"""Falador White Knight low iron-strapped munitions crate (960x540x460mm)."""
import sand3d as s3d

PANEL_MAT = ('oak', '#6E4C2D')
FRAME_MAT = ('steel', '#454B54')
TRIM_MAT = ('brass', '#D1A848')


def build():
    parts = []
    # Bottom skids seated at z=0
    for i, sy in enumerate((-1, 1)):
        skid = s3d.at(s3d.box("crate_skid_%d" % i, 960, 74, 48), y=sy * 206, z=0)
        parts.append(s3d.material(skid, *FRAME_MAT))
    core = s3d.at(s3d.box("crate_core", 904, 484, 372), z=48)
    parts.append(s3d.material(core, *PANEL_MAT))
    # Corner vertical battens + top/bottom perimeter rails
    for i, (sx, sy) in enumerate(((-1, -1), (1, -1), (-1, 1), (1, 1))):
        post = s3d.at(s3d.box("corner_batten_%d" % i, 68, 68, 412), x=sx * 446, y=sy * 236, z=48)
        parts.append(s3d.material(post, *FRAME_MAT))
    for i, rz in enumerate((48, 392)):
        rf = s3d.at(s3d.box("rail_f_%d" % i, 960, 36, 68), y=-252, z=rz)
        rb = s3d.at(s3d.box("rail_b_%d" % i, 960, 36, 68), y=252, z=rz)
        rl = s3d.at(s3d.box("rail_l_%d" % i, 36, 540, 68), x=-462, z=rz)
        rr = s3d.at(s3d.box("rail_r_%d" % i, 36, 540, 68), x=462, z=rz)
        parts.extend([s3d.material(rf, *FRAME_MAT), s3d.material(rb, *FRAME_MAT), s3d.material(rl, *FRAME_MAT), s3d.material(rr, *FRAME_MAT)])
    lid = s3d.at(s3d.box("crate_lid", 940, 520, 36), z=424)
    parts.append(s3d.material(lid, *PANEL_MAT))
    for i, (sx, sy) in enumerate(((-1, -1), (1, -1), (-1, 1), (1, 1))):
        br = s3d.at(s3d.box("iron_corner_%d" % i, 86, 86, 86), x=sx * 444, y=sy * 234, z=374)
        parts.append(s3d.material(br, *TRIM_MAT))
    return s3d.assembly("crate_falador_ammo", *parts)
