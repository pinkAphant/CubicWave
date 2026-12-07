"""Grand Exchange heavy double-braced vault shipping crate (900x900x900mm)."""
import sand3d as s3d

PANEL_MAT = ('oak', '#754F2D')
FRAME_MAT = ('steel', '#2E3138')
TRIM_MAT = ('brass', '#CFA646')


def build():
    parts = []
    # Bottom skids seated at z=0
    for i, sy in enumerate((-1, 1)):
        skid = s3d.at(s3d.box("crate_skid_%d" % i, 900, 74, 48), y=sy * 386, z=0)
        parts.append(s3d.material(skid, *FRAME_MAT))
    core = s3d.at(s3d.box("crate_core", 844, 844, 812), z=48)
    parts.append(s3d.material(core, *PANEL_MAT))
    # Corner vertical battens + top/bottom perimeter rails
    for i, (sx, sy) in enumerate(((-1, -1), (1, -1), (-1, 1), (1, 1))):
        post = s3d.at(s3d.box("corner_batten_%d" % i, 68, 68, 852), x=sx * 416, y=sy * 416, z=48)
        parts.append(s3d.material(post, *FRAME_MAT))
    for i, rz in enumerate((48, 832)):
        rf = s3d.at(s3d.box("rail_f_%d" % i, 900, 36, 68), y=-432, z=rz)
        rb = s3d.at(s3d.box("rail_b_%d" % i, 900, 36, 68), y=432, z=rz)
        rl = s3d.at(s3d.box("rail_l_%d" % i, 36, 900, 68), x=-432, z=rz)
        rr = s3d.at(s3d.box("rail_r_%d" % i, 36, 900, 68), x=432, z=rz)
        parts.extend([s3d.material(rf, *FRAME_MAT), s3d.material(rb, *FRAME_MAT), s3d.material(rl, *FRAME_MAT), s3d.material(rr, *FRAME_MAT)])
    lid = s3d.at(s3d.box("crate_lid", 880, 880, 36), z=864)
    parts.append(s3d.material(lid, *PANEL_MAT))
    diag_f = s3d.at(s3d.box("diag_brace_f", 792, 28, 56), y=-434, z=450, ry=42)
    diag_b = s3d.at(s3d.box("diag_brace_b", 792, 28, 56), y=434, z=450, ry=-42)
    parts.extend([s3d.material(diag_f, *FRAME_MAT), s3d.material(diag_b, *FRAME_MAT)])
    return s3d.assembly("crate_reinforced_vault", *parts)
