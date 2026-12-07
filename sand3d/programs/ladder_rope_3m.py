"""ladder_rope_3m — Treefort Knotted Rope & Birch-Rung Climbing Ladder (800 x 200 x 3000 mm).

Twin vertical hemp rope lines (x = +/-320, z in [0, 3000], #c2a675) with forged iron
top hooks (y in [-100, +100], total Y depth 200 mm) and 10 horizontal 12-gon notched
wooden rungs (x in [-400, +400], total X width 800 mm, #7a5230) tied with dark rope
lashings (no_collider on knots).
"""
import sand3d as s3d

W, D, H = 800, 200, 3000
HEMP = ("fabric", "#c2a675")
BIRCH_RUNG = ("birch", "#7a5230")
LASHING = ("fabric", "#3b2818")
IRON = ("painted_metal", "#2c3038")

PIECE_META = {
    "colliderMode": "box",
    "no_collider": ["rope_knots"],
}


def build():
    # Twin vertical hemp rope lines (x = +/-320, z in [0, 2860])
    ropes = None
    for sx in (-320, 320):
        line = s3d.at(s3d.extrude("rope_lines", s3d.polygon(8, 36), 2860), x=sx, z=0)
        ropes = line if ropes is None else s3d.join(ropes, line)
    s3d.material(ropes, *HEMP)

    # Forged iron top hooks spanning y in [-100, +100] (D = 200) and reaching z = 3000
    hooks = None
    for sx in (-320, 320):
        stem = s3d.at(s3d.box("iron_hooks", 36, 40, 140), x=sx, y=-80, z=2820)
        arch = s3d.at(s3d.box("hook_top", 36, 200, 40), x=sx, y=0, z=2960)
        tip = s3d.at(s3d.box("hook_tip", 36, 36, 110), x=sx, y=82, z=2850)
        h_part = s3d.join(stem, arch, tip)
        hooks = h_part if hooks is None else s3d.join(hooks, h_part)
    s3d.material(hooks, *IRON)

    # 10 horizontal 12-gon wooden rungs (x in [-400, +400], total X = 800 mm)
    rungs = None
    knots = None
    for k in range(10):
        rz = 220 + k * 275
        rung = s3d.at(
            s3d.extrude("birch_rungs", s3d.polygon(12, 54), W),
            ry=90, x=-W / 2, y=0, z=rz,
        )
        rungs = rung if rungs is None else s3d.join(rungs, rung)
        for sx in (-320, 320):
            knot = s3d.at(s3d.box("rope_knots", 68, 72, 68), x=sx, y=0, z=rz - 34)
            knots = knot if knots is None else s3d.join(knots, knot)
    s3d.material(rungs, *BIRCH_RUNG)
    s3d.material(knots, *LASHING)

    return s3d.assembly("ladder_rope_3m", ropes, hooks, rungs, knots)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/ladder_rope_3m.glb")
