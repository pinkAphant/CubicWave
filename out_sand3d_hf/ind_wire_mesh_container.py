"""Industrial galvanized wire-mesh bulk parts stillage cage (1200x1000x960mm)."""
import sand3d as s3d

STEEL = ("brushed_steel", "#A4ACB4")
CAST_GREY = ("painted_metal", "#585E66")


def build():
    parts = []
    # 4-foot stackable fork-entry base (z=0..180)
    for name, fx, fy in [("fl", -540, -440), ("fr", 540, -440), ("rl", -540, 440), ("rr", 540, 440)]:
        parts.append(s3d.at(s3d.material(s3d.box(f"foot_{name}", 120, 120, 120), *STEEL), x=fx, y=fy, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("base_deck", 1200, 1000, 60), *STEEL), x=0, y=0, z=120))

    # 4 corner posts + top perimeter rails (z=180..960)
    for name, px, py in [("fl", -580, -480), ("fr", 580, -480), ("rl", -580, 480), ("rr", 580, 480)]:
        parts.append(s3d.at(s3d.material(s3d.box(f"post_{name}", 40, 40, 780), *STEEL), x=px, y=py, z=180))
    parts.append(s3d.at(s3d.material(s3d.box("top_rail_l", 40, 920, 40), *STEEL), x=-580, y=0, z=920))
    parts.append(s3d.at(s3d.material(s3d.box("top_rail_r", 40, 920, 40), *STEEL), x=580, y=0, z=920))
    parts.append(s3d.at(s3d.material(s3d.box("top_rail_b", 1120, 40, 40), *STEEL), x=0, y=480, z=920))

    # 14mm grid bars on left, right, back, and lower front
    for side, sx in [("l", -580), ("r", 580)]:
        for i, by in enumerate([-300, -150, 0, 150, 300]):
            parts.append(s3d.at(s3d.material(s3d.box(f"vbar_{side}_{i}", 14, 14, 740), *STEEL), x=sx, y=by, z=180))
        for j, bz in enumerate([360, 560, 760]):
            parts.append(s3d.at(s3d.material(s3d.box(f"hbar_{side}_{j}", 12, 920, 14), *STEEL), x=sx + (10 if sx > 0 else -10), y=0, z=bz))

    for i, bx in enumerate([-360, -180, 0, 180, 360]):
        parts.append(s3d.at(s3d.material(s3d.box(f"vbar_back_{i}", 14, 14, 740), *STEEL), x=bx, y=480, z=180))
    for j, bz in enumerate([360, 560, 760]):
        parts.append(s3d.at(s3d.material(s3d.box(f"hbar_back_{j}", 1120, 14, 14), *STEEL), x=0, y=492, z=bz))

    # Lower fixed front panel (z=180..520)
    parts.append(s3d.at(s3d.material(s3d.box("front_mid_bar", 1120, 30, 30), *STEEL), x=0, y=-480, z=500))
    for i, bx in enumerate([-360, -180, 0, 180, 360]):
        parts.append(s3d.at(s3d.material(s3d.box(f"front_lo_vbar_{i}", 14, 14, 320), *STEEL), x=bx, y=-480, z=180))

    # Cast grey industrial parts inside cage
    for i, (cx, cy) in enumerate([(-280, 120), (0, 160), (260, 80), (-180, -160), (160, -140)]):
        parts.append(s3d.at(s3d.material(s3d.box(f"cast_part_{i+1}", 190, 150, 130), *CAST_GREY), x=cx, y=cy, z=180))

    # Front half-height drop-down mesh access gate (z=530..950) hinged at mid-height
    g_top = s3d.at(s3d.material(s3d.box("gate_top_bar", 1120, 28, 28), *STEEL), x=0, y=-480, z=922)
    g_bot = s3d.at(s3d.material(s3d.box("gate_bot_bar", 1120, 28, 28), *STEEL), x=0, y=-480, z=530)
    g_vbars = [
        s3d.at(s3d.material(s3d.box(f"gate_vbar_{i}", 14, 14, 364), *STEEL), x=bx, y=-480, z=558)
        for i, bx in enumerate([-360, -180, 0, 180, 360])
    ]
    gate_grp = s3d.group("drop_gate_group", g_top, g_bot, *g_vbars)
    s3d.joint(
        "drop_gate_hinge",
        gate_grp,
        on=s3d.bbox(parts[19], "-Y+Z"),
        kind="revolute",
        axis="X",
        range=(0, 165),
    )

    return s3d.assembly("ind_wire_mesh_container", *parts, gate_grp)
