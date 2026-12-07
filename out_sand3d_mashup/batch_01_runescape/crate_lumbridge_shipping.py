"""Lumbridge standard pine shipping crate with X-bracing (760x760x760mm)."""
import sand3d as s3d

PANEL_MAT = ('pine', '#9C7546')
FRAME_MAT = ('oak', '#7A5530')
TRIM_MAT = ('steel', '#3B3F46')


def build():
    parts = []
    # Bottom skids seated at z=0
    for i, sy in enumerate((-1, 1)):
        skid = s3d.at(s3d.box("crate_skid_%d" % i, 760, 74, 48), y=sy * 316, z=0)
        parts.append(s3d.material(skid, *FRAME_MAT))
    core = s3d.at(s3d.box("crate_core", 704, 704, 672), z=48)
    parts.append(s3d.material(core, *PANEL_MAT))
    # Corner vertical battens + top/bottom perimeter rails
    for i, (sx, sy) in enumerate(((-1, -1), (1, -1), (-1, 1), (1, 1))):
        post = s3d.at(s3d.box("corner_batten_%d" % i, 68, 68, 712), x=sx * 346, y=sy * 346, z=48)
        parts.append(s3d.material(post, *FRAME_MAT))
    for i, rz in enumerate((48, 692)):
        rf = s3d.at(s3d.box("rail_f_%d" % i, 760, 36, 68), y=-362, z=rz)
        rb = s3d.at(s3d.box("rail_b_%d" % i, 760, 36, 68), y=362, z=rz)
        rl = s3d.at(s3d.box("rail_l_%d" % i, 36, 760, 68), x=-362, z=rz)
        rr = s3d.at(s3d.box("rail_r_%d" % i, 36, 760, 68), x=362, z=rz)
        parts.extend([s3d.material(rf, *FRAME_MAT), s3d.material(rb, *FRAME_MAT), s3d.material(rl, *FRAME_MAT), s3d.material(rr, *FRAME_MAT)])
    lid = s3d.at(s3d.box("crate_lid", 740, 740, 36), z=724)
    parts.append(s3d.material(lid, *PANEL_MAT))
    diag_f = s3d.at(s3d.box("diag_brace_f", 668, 28, 56), y=-364, z=380, ry=42)
    diag_b = s3d.at(s3d.box("diag_brace_b", 668, 28, 56), y=364, z=380, ry=-42)
    parts.extend([s3d.material(diag_f, *FRAME_MAT), s3d.material(diag_b, *FRAME_MAT)])
    return s3d.assembly("crate_lumbridge_shipping", *parts)
