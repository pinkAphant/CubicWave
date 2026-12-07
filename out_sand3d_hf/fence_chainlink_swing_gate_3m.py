"""C12 3000mm chainlink fence with a real hinged walk-through swing gate at z=0
(3000x160x2200mm). Static mesh bays flank a 1380mm tubular steel gate leaf with
diagonal brace and drop-fork latch on joint gate_hinge (revolute Z, 0..115 deg).
"""
import math

import sand3d as s3d

STEEL = ("steel", "#9AA3AB")
BRUSH = ("brushed_steel", "#B8BEC4")
CONC = ("concrete", "#8E8A82")

PIECE_META = {"mass_kg": {"gate_hinge": 18.0}}


def mesh_xz(parts, prefix, x0, x1, z0, z1, mat, pitch=320, t=16, y=0):
    r2 = math.sqrt(2.0)
    i = 0
    k = math.ceil((x0 - z1) / pitch) * pitch
    while k <= x1 - z0:
        xa, xb = max(x0, z0 + k), min(x1, z1 + k)
        if xb - xa >= 60:
            parts.append(s3d.material(s3d.at(
                s3d.cylinder(f"{prefix}_a{i}", t, int((xb - xa) * r2)),
                x=int(xa), y=y, z=int(xa - k), ry=45), *mat))
            i += 1
        k += pitch
    j = 0
    m = math.ceil((x0 + z0) / pitch) * pitch
    while m <= x1 + z1:
        xa, xb = max(x0, m - z1), min(x1, m - z0)
        if xb - xa >= 60:
            parts.append(s3d.material(s3d.at(
                s3d.cylinder(f"{prefix}_b{j}", t, int((xb - xa) * r2)),
                x=int(xa), y=y, z=int(m - xa), ry=135), *mat))
            j += 1
        m += pitch


def build():
    parts = []
    posts = {}
    with s3d.facets(8):
        for px, fx, tag, dd in ((-1458, -1435, "end_w", 76),
                                (1458, 1435, "end_e", 76),
                                (-720, -720, "hinge", 84),
                                (720, 720, "latch", 84)):
            parts.append(s3d.material(
                s3d.at(s3d.box(f"footing_{tag}", 130, 160, 80), x=fx, z=0), *CONC))
            posts[tag] = s3d.material(
                s3d.at(s3d.cylinder(f"post_{tag}", dd, 2120), x=px, z=80), *STEEL)
            parts.append(posts[tag])
        for zc, tag in ((2164, "top"), (144, "bot")):
            parts.append(s3d.material(
                s3d.at(s3d.cylinder(f"rail_w_{tag}", 48, 738),
                       x=-1458, z=zc, ry=90), *BRUSH))
            parts.append(s3d.material(
                s3d.at(s3d.cylinder(f"rail_e_{tag}", 48, 738),
                       x=720, z=zc, ry=90), *BRUSH))
    with s3d.facets(4):
        mesh_xz(parts, "mesh_w", -1458, -700, 144, 2164, STEEL)
    with s3d.facets(4):
        mesh_xz(parts, "mesh_e", 700, 1458, 144, 2164, STEEL)

    # --- gate leaf: 1380 wide tubular frame with mesh and diagonal brace ---
    leaf = []
    with s3d.facets(8):
        for sx in (-1, 1):
            leaf.append(s3d.material(
                s3d.at(s3d.cylinder(f"leaf_stile_{'w' if sx < 0 else 'e'}", 48, 1960),
                       x=sx * 666, z=120), *BRUSH))
        for zc, tag in ((2056, "top"), (144, "bot")):
            leaf.append(s3d.material(
                s3d.at(s3d.cylinder(f"leaf_rail_{tag}", 48, 1332),
                       x=-666, z=zc, ry=90), *BRUSH))
    leaf.append(s3d.material(s3d.at(
        s3d.box("leaf_brace", 24, 24, 2264), x=-642, z=168, ry=34.6), *BRUSH))
    with s3d.facets(4):
        mesh_xz(leaf, "leaf_mesh", -666, 666, 144, 2056, STEEL, pitch=340)
    leaf.append(s3d.material(
        s3d.at(s3d.box("drop_fork_latch", 40, 24, 320), x=648, y=-32, z=900), *BRUSH))
    leaf.append(s3d.material(
        s3d.at(s3d.box("latch_handle", 120, 20, 20), x=600, y=-38, z=1180), *BRUSH))
    gate = s3d.group("gate_leaf", *leaf)
    s3d.joint("gate_hinge", gate, on=s3d.bbox(posts["hinge"], "+X"),
              kind="revolute", axis="Z", range=(0, 115))
    parts.append(gate)

    return s3d.assembly("fence_chainlink_swing_gate_3m", *parts)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d_hf/fence_chainlink_swing_gate_3m.glb")
