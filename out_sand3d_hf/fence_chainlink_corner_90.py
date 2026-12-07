"""C12 90-degree L-corner chainlink fence module at z=0 (1500x1500x2200mm).
Heavy corner post with concrete footing, two braced 1460mm wings along +X and +Y
to end line posts, top/bottom rails, diagonal corner truss struts, and 16mm
crisscross diamond-mesh infill bars.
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


def mesh_yz(parts, prefix, y0, y1, z0, z1, mat, pitch=320, t=16, x=0):
    r2 = math.sqrt(2.0)
    i = 0
    k = math.ceil((y0 - z1) / pitch) * pitch
    while k <= y1 - z0:
        ya, yb = max(y0, z0 + k), min(y1, z1 + k)
        if yb - ya >= 60:
            parts.append(s3d.material(s3d.at(
                s3d.cylinder(f"{prefix}_a{i}", t, int((yb - ya) * r2)),
                x=x, y=int(ya), z=int(ya - k), rx=-45), *mat))
            i += 1
        k += pitch
    j = 0
    m = math.ceil((y0 + z0) / pitch) * pitch
    while m <= y1 + z1:
        ya, yb = max(y0, m - z1), min(y1, m - z0)
        if yb - ya >= 60:
            parts.append(s3d.material(s3d.at(
                s3d.cylinder(f"{prefix}_b{j}", t, int((yb - ya) * r2)),
                x=x, y=int(ya), z=int(m - ya), rx=-135), *mat))
            j += 1
        m += pitch


def build():
    parts = []
    with s3d.facets(8):
        parts.append(s3d.material(
            s3d.at(s3d.box("corner_footing", 160, 160, 90), x=80, y=80, z=0), *CONC))
        parts.append(s3d.material(
            s3d.at(s3d.cylinder("corner_post", 90, 2110), x=45, y=45, z=90), *STEEL))
        parts.append(s3d.material(
            s3d.at(s3d.box("footing_x", 120, 120, 80), x=1440, y=60, z=0), *CONC))
        parts.append(s3d.material(
            s3d.at(s3d.cylinder("end_post_x", 76, 2120), x=1462, y=45, z=80), *STEEL))
        parts.append(s3d.material(
            s3d.at(s3d.box("footing_y", 120, 120, 80), x=60, y=1440, z=0), *CONC))
        parts.append(s3d.material(
            s3d.at(s3d.cylinder("end_post_y", 76, 2120), x=45, y=1462, z=80), *STEEL))
        for zc, tag in ((2164, "top"), (144, "bot")):
            parts.append(s3d.material(
                s3d.at(s3d.cylinder(f"rail_x_{tag}", 48, 1417),
                       x=45, y=45, z=zc, ry=90), *STEEL))
            parts.append(s3d.material(
                s3d.at(s3d.cylinder(f"rail_y_{tag}", 48, 1417),
                       x=45, y=45, z=zc, rx=-90), *STEEL))
    # diagonal corner truss struts from the wing bottom rails up to the corner post
    parts.append(s3d.material(s3d.at(
        s3d.box("truss_strut_x", 24, 24, 1430), x=760, y=45, z=144, ry=-28.6), *STEEL))
    parts.append(s3d.material(s3d.at(
        s3d.box("truss_strut_y", 24, 24, 1430), x=45, y=760, z=144, rx=28.6), *STEEL))
    with s3d.facets(4):
        mesh_xz(parts, "mesh_x", 45, 1462, 144, 2164, STEEL, y=45)
    with s3d.facets(4):
        mesh_yz(parts, "mesh_y", 45, 1462, 144, 2164, STEEL, x=45)
    return s3d.assembly("fence_chainlink_corner_90", *parts)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d_hf/fence_chainlink_corner_90.glb")
