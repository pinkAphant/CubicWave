"""3000mm chainlink fence with a real walk-through bolt-cutter breach at z=0
(3000x380x2200mm). Steel end posts on concrete pads, intact top rail,
diamond-mesh lattice on the left/right/top borders, and a clean 1050x1680 open
aperture framed by jagged curled-back cut edges folded outward along +Y.
"""
import math

import sand3d as s3d

STEEL = ("steel", "#9AA3AB")
CONC = ("concrete", "#8E8A82")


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
    with s3d.facets(8):
        for sx in (-1, 1):
            tag = "w" if sx < 0 else "e"
            parts.append(s3d.material(
                s3d.at(s3d.box(f"footing_{tag}", 300, 380, 80),
                       x=sx * 1350, z=0), *CONC))
            parts.append(s3d.material(
                s3d.at(s3d.cylinder(f"end_post_{tag}", 76, 2120),
                       x=sx * 1460, z=80), *STEEL))
        parts.append(s3d.material(
            s3d.at(s3d.cylinder("rail_top", 48, 2920),
                   x=-1460, z=2164, ry=90), *STEEL))
    # intact lattice on left / right / top borders of the breach
    with s3d.facets(4):
        mesh_xz(parts, "mesh_w", -1460, -510, 8, 2164, STEEL)
    with s3d.facets(4):
        mesh_xz(parts, "mesh_e", 510, 1460, 8, 2164, STEEL)
    with s3d.facets(4):
        mesh_xz(parts, "mesh_t", -540, 540, 1660, 2164, STEEL, y=8)
    # jagged cut edges framing the aperture
    for sx in (-1, 1):
        tag = "w" if sx < 0 else "e"
        parts.append(s3d.material(
            s3d.at(s3d.box(f"cut_edge_{tag}", 16, 16, 1680), x=sx * 525, z=0),
            *STEEL))
        for j, zc in enumerate((350, 850, 1350)):
            with s3d.facets(4):
                parts.append(s3d.material(s3d.at(
                    s3d.cylinder(f"curl_{tag}_{j}", 16, 200),
                    x=sx * 525, y=0, z=zc, rx=-50 - j * 8), *STEEL))
    parts.append(s3d.material(
        s3d.at(s3d.box("cut_edge_top", 1050, 16, 16), x=0, y=8, z=1672), *STEEL))
    for j, xc in enumerate((-300, 0, 300)):
        with s3d.facets(4):
            parts.append(s3d.material(s3d.at(
                s3d.cylinder(f"curl_top_{j}", 16, 180),
                x=xc, y=0, z=1680, rx=-46 - j * 10), *STEEL))
    return s3d.assembly("fence_chainlink_hole_cut_3m", *parts)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d_hf/fence_chainlink_hole_cut_3m.glb")
