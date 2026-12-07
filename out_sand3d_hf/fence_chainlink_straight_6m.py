"""C12 double-bay 6000mm galvanized chainlink industrial fence run at z=0
(6000x120x2200mm). Three line posts with concrete collars, continuous top/bottom
rails, center rail, and crisscross 16mm diamond-mesh lattice in both bays.
"""
import math

import sand3d as s3d

STEEL = ("steel", "#9AA3AB")
CONC = ("concrete", "#8E8A82")


def mesh_xz(parts, prefix, x0, x1, z0, z1, mat, pitch=300, t=16, y=0):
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
    with s3d.facets(8):
        for px, tag in ((-2960, "w"), (0, "c"), (2960, "e")):
            parts.append(s3d.material(
                s3d.at(s3d.box(f"footing_collar_{tag}", 120, 120, 80),
                       x=px - (20 if px > 0 else -20) if px else 0, z=0), *CONC))
            parts.append(s3d.material(
                s3d.at(s3d.cylinder(f"line_post_{tag}", 76, 2120),
                       x=px, z=80), *STEEL))
        for zc, tag in ((2164, "top"), (144, "bot"), (1154, "mid")):
            parts.append(s3d.material(
                s3d.at(s3d.cylinder(f"rail_{tag}", 48, 5920),
                       x=-2960, z=zc, ry=90), *STEEL))
    with s3d.facets(4):
        mesh_xz(parts, "mesh_w", -2960, 0, 144, 2164, STEEL)
    with s3d.facets(4):
        mesh_xz(parts, "mesh_e", 0, 2960, 144, 2164, STEEL)
    return s3d.assembly("fence_chainlink_straight_6m", *parts)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d_hf/fence_chainlink_straight_6m.glb")
