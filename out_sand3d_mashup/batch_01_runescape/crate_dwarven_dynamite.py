"""Keldagrim dwarven red-stenciled blasting-powder crate (800x580x560mm)."""
import sand3d as s3d

PANEL_MAT = ('oak', '#734E2C')
FRAME_MAT = ('painted_metal', '#A62626')
TRIM_MAT = ('steel', '#383C44')


def build():
    parts = []
    # Bottom skids seated at z=0
    for i, sy in enumerate((-1, 1)):
        skid = s3d.at(s3d.box("crate_skid_%d" % i, 800, 74, 48), y=sy * 226, z=0)
        parts.append(s3d.material(skid, *FRAME_MAT))
    core = s3d.at(s3d.box("crate_core", 744, 524, 472), z=48)
    parts.append(s3d.material(core, *PANEL_MAT))
    # Corner vertical battens + top/bottom perimeter rails
    for i, (sx, sy) in enumerate(((-1, -1), (1, -1), (-1, 1), (1, 1))):
        post = s3d.at(s3d.box("corner_batten_%d" % i, 68, 68, 512), x=sx * 366, y=sy * 256, z=48)
        parts.append(s3d.material(post, *FRAME_MAT))
    for i, rz in enumerate((48, 492)):
        rf = s3d.at(s3d.box("rail_f_%d" % i, 800, 36, 68), y=-272, z=rz)
        rb = s3d.at(s3d.box("rail_b_%d" % i, 800, 36, 68), y=272, z=rz)
        rl = s3d.at(s3d.box("rail_l_%d" % i, 36, 580, 68), x=-382, z=rz)
        rr = s3d.at(s3d.box("rail_r_%d" % i, 36, 580, 68), x=382, z=rz)
        parts.extend([s3d.material(rf, *FRAME_MAT), s3d.material(rb, *FRAME_MAT), s3d.material(rl, *FRAME_MAT), s3d.material(rr, *FRAME_MAT)])
    lid = s3d.at(s3d.box("crate_lid", 780, 560, 36), z=524)
    parts.append(s3d.material(lid, *PANEL_MAT))
    for i, (sx, sy) in enumerate(((-1, -1), (1, -1), (-1, 1), (1, 1))):
        br = s3d.at(s3d.box("iron_corner_%d" % i, 86, 86, 86), x=sx * 364, y=sy * 254, z=474)
        parts.append(s3d.material(br, *TRIM_MAT))
    return s3d.assembly("crate_dwarven_dynamite", *parts)
