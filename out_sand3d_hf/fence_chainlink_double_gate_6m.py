"""C12 6000mm industrial vehicle driveway double chainlink swing gate at z=0
(6000x200x2400mm). Two d110 terminal posts in concrete footings flank a 5760mm
clearance; two braced steel-pipe leaves with 16mm diamond mesh, center drop-rod
and brass padlock hasp on gate_left_hinge (0..105) / gate_right_hinge (-105..0)
revolute Z joints.
"""
import math

import sand3d as s3d

STEEL = ("steel", "#9AA3AB")
BRASS = ("brass", "#D8A84E")
CONC = ("concrete", "#8E8A82")

PIECE_META = {"mass_kg": {"gate_left_hinge": 60.0, "gate_right_hinge": 60.0}}


def mesh_xz(parts, prefix, x0, x1, z0, z1, mat, pitch=340, t=16, y=0):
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


def leaf_frame(prefix, xc):
    """Pipe leaf frame centred at xc, z = 120..2240, stiles wrapping the posts."""
    leaf = []
    with s3d.facets(6):
        for sx in (-1, 1):
            leaf.append(s3d.material(
                s3d.at(s3d.cylinder(f"{prefix}_stile_{'w' if sx < 0 else 'e'}",
                                    48, 2120), x=xc + sx * 1412, z=120), *STEEL))
        for zc, tag in ((2216, "top"), (144, "bot")):
            leaf.append(s3d.material(
                s3d.at(s3d.cylinder(f"{prefix}_rail_{tag}", 42, 2872),
                       x=xc - 1436, z=zc, ry=90), *STEEL))
    leaf.append(s3d.material(s3d.at(
        s3d.box(f"{prefix}_brace", 24, 24, 3435), x=xc - 1388, z=168,
        ry=53.9), *STEEL))
    with s3d.facets(4):
        mesh_xz(leaf, f"{prefix}_mesh", xc - 1412, xc + 1412, 144, 2216, STEEL)
    return leaf


def build():
    parts = []
    posts = {}
    with s3d.facets(6):
        for sx, tag in ((-1, "w"), (1, "e")):
            parts.append(s3d.material(
                s3d.at(s3d.box(f"footing_{tag}", 200, 200, 100),
                       x=sx * 2900, z=0), *CONC))
            posts[tag] = s3d.material(
                s3d.at(s3d.cylinder(f"terminal_post_{tag}", 110, 2300),
                       x=sx * 2940, z=100), *STEEL)
            parts.append(posts[tag])

    left = leaf_frame("leaf_l", -1455)
    left.append(s3d.material(
        s3d.at(s3d.box("drop_rod", 32, 32, 1500), x=-43, y=0, z=0), *STEEL))
    left.append(s3d.material(
        s3d.at(s3d.box("rod_guide", 60, 20, 60), x=-43, y=-24, z=1500), *STEEL))
    gate_l = s3d.group("gate_left_leaf", *left)
    s3d.joint("gate_left_hinge", gate_l, on=s3d.bbox(posts["w"], "+X"),
              kind="revolute", axis="Z", range=(0, 105))
    parts.append(gate_l)

    right = leaf_frame("leaf_r", 1455)
    right.append(s3d.material(
        s3d.at(s3d.box("hasp_plate", 120, 16, 60), x=20, y=-20, z=1100), *BRASS))
    with s3d.facets(6):
        right.append(s3d.material(
            s3d.at(s3d.torus("padlock_ring", 60, 14), x=20, y=-26, z=1130,
                   rx=90), *BRASS))
    gate_r = s3d.group("gate_right_leaf", *right)
    s3d.joint("gate_right_hinge", gate_r, on=s3d.bbox(posts["e"], "-X"),
              kind="revolute", axis="Z", range=(-105, 0))
    parts.append(gate_r)

    return s3d.assembly("fence_chainlink_double_gate_6m", *parts)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d_hf/fence_chainlink_double_gate_6m.glb")
