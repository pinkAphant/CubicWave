"""Varrock banded merchant spice crate with wax-stamped lid (700x700x700mm)."""
import sand3d as s3d

PANEL_MAT = ('walnut', '#613E24')
FRAME_MAT = ('oak', '#855C36')
TRIM_MAT = ('velvet', '#9E222E')


def build():
    parts = []
    # Bottom skids seated at z=0
    for i, sy in enumerate((-1, 1)):
        skid = s3d.at(s3d.box("crate_skid_%d" % i, 700, 74, 48), y=sy * 286, z=0)
        parts.append(s3d.material(skid, *FRAME_MAT))
    core = s3d.at(s3d.box("crate_core", 644, 644, 612), z=48)
    parts.append(s3d.material(core, *PANEL_MAT))
    # Corner vertical battens + top/bottom perimeter rails
    for i, (sx, sy) in enumerate(((-1, -1), (1, -1), (-1, 1), (1, 1))):
        post = s3d.at(s3d.box("corner_batten_%d" % i, 68, 68, 652), x=sx * 316, y=sy * 316, z=48)
        parts.append(s3d.material(post, *FRAME_MAT))
    for i, rz in enumerate((48, 632)):
        rf = s3d.at(s3d.box("rail_f_%d" % i, 700, 36, 68), y=-332, z=rz)
        rb = s3d.at(s3d.box("rail_b_%d" % i, 700, 36, 68), y=332, z=rz)
        rl = s3d.at(s3d.box("rail_l_%d" % i, 36, 700, 68), x=-332, z=rz)
        rr = s3d.at(s3d.box("rail_r_%d" % i, 36, 700, 68), x=332, z=rz)
        parts.extend([s3d.material(rf, *FRAME_MAT), s3d.material(rb, *FRAME_MAT), s3d.material(rl, *FRAME_MAT), s3d.material(rr, *FRAME_MAT)])
    lid = s3d.at(s3d.box("crate_lid", 680, 680, 36), z=664)
    parts.append(s3d.material(lid, *PANEL_MAT))
    diag_f = s3d.at(s3d.box("diag_brace_f", 616, 28, 56), y=-334, z=350, ry=42)
    diag_b = s3d.at(s3d.box("diag_brace_b", 616, 28, 56), y=334, z=350, ry=-42)
    parts.extend([s3d.material(diag_f, *FRAME_MAT), s3d.material(diag_b, *FRAME_MAT)])
    return s3d.assembly("crate_varrock_spice", *parts)
