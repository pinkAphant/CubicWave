"""Port Sarim tall maritime cargo crate with iron corners (840x720x920mm)."""
import sand3d as s3d

PANEL_MAT = ('oak', '#7A5430')
FRAME_MAT = ('walnut', '#5B3D24')
TRIM_MAT = ('steel', '#34383F')


def build():
    parts = []
    # Bottom skids seated at z=0
    for i, sy in enumerate((-1, 1)):
        skid = s3d.at(s3d.box("crate_skid_%d" % i, 840, 74, 48), y=sy * 296, z=0)
        parts.append(s3d.material(skid, *FRAME_MAT))
    core = s3d.at(s3d.box("crate_core", 784, 664, 832), z=48)
    parts.append(s3d.material(core, *PANEL_MAT))
    # Corner vertical battens + top/bottom perimeter rails
    for i, (sx, sy) in enumerate(((-1, -1), (1, -1), (-1, 1), (1, 1))):
        post = s3d.at(s3d.box("corner_batten_%d" % i, 68, 68, 872), x=sx * 386, y=sy * 326, z=48)
        parts.append(s3d.material(post, *FRAME_MAT))
    for i, rz in enumerate((48, 852)):
        rf = s3d.at(s3d.box("rail_f_%d" % i, 840, 36, 68), y=-342, z=rz)
        rb = s3d.at(s3d.box("rail_b_%d" % i, 840, 36, 68), y=342, z=rz)
        rl = s3d.at(s3d.box("rail_l_%d" % i, 36, 720, 68), x=-402, z=rz)
        rr = s3d.at(s3d.box("rail_r_%d" % i, 36, 720, 68), x=402, z=rz)
        parts.extend([s3d.material(rf, *FRAME_MAT), s3d.material(rb, *FRAME_MAT), s3d.material(rl, *FRAME_MAT), s3d.material(rr, *FRAME_MAT)])
    lid = s3d.at(s3d.box("crate_lid", 820, 700, 36), z=884)
    parts.append(s3d.material(lid, *PANEL_MAT))
    for i, (sx, sy) in enumerate(((-1, -1), (1, -1), (-1, 1), (1, 1))):
        br = s3d.at(s3d.box("iron_corner_%d" % i, 86, 86, 86), x=sx * 384, y=sy * 324, z=834)
        parts.append(s3d.material(br, *TRIM_MAT))
    return s3d.assembly("crate_port_sarim_cargo", *parts)
