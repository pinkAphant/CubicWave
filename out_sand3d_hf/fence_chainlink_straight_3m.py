"""C12 modular 3000mm galvanized chainlink perimeter fence segment at z=0
(3000x120x2200mm). Two tubular steel end posts in concrete footing collars,
top/bottom pipe rails, mid tension bar, and crisscross 16mm diamond-lattice bars.
"""
import math

import sand3d as s3d

STEEL = ("steel", "#9AA3AB")
BRUSH = ("brushed_steel", "#B8BEC4")
CONC = ("concrete", "#8E8A82")


def mesh_xz(parts, prefix, x0, x1, z0, z1, mat, pitch=300, t=16, y=0):
    r2 = math.sqrt(2.0)
    i = 0
    k = math.ceil((x0 - z1) / pitch) * pitch
    while k <= x1 - z0:                      # slope +1 : z = x - k
        xa, xb = max(x0, z0 + k), min(x1, z1 + k)
        if xb - xa >= 60:
            parts.append(s3d.material(s3d.at(
                s3d.cylinder(f"{prefix}_a{i}", t, int((xb - xa) * r2)),
                x=int(xa), y=y, z=int(xa - k), ry=45), *mat))
            i += 1
        k += pitch
    j = 0
    m = math.ceil((x0 + z0) / pitch) * pitch
    while m <= x1 + z1:                      # slope -1 : z = m - x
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
        for sx in (-1, 1):
            tag = "w" if sx < 0 else "e"
            parts.append(s3d.material(
                s3d.at(s3d.box(f"footing_collar_{tag}", 120, 120, 80),
                       x=sx * 1440, z=0), *CONC))
            parts.append(s3d.material(
                s3d.at(s3d.cylinder(f"end_post_{tag}", 76, 2120),
                       x=sx * 1460, z=80), *STEEL))
        for zc, tag in ((2164, "top"), (144, "bot")):
            parts.append(s3d.material(
                s3d.at(s3d.cylinder(f"rail_{tag}", 48, 2920),
                       x=-1460, z=zc, ry=90), *BRUSH))
    parts.append(s3d.material(
        s3d.at(s3d.box("tension_bar_mid", 2844, 16, 16), x=0, z=1100), *STEEL))
    with s3d.facets(4):
        mesh_xz(parts, "mesh", -1460, 1460, 144, 2164, STEEL)
    return s3d.assembly("fence_chainlink_straight_3m", *parts)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d_hf/fence_chainlink_straight_3m.glb")
