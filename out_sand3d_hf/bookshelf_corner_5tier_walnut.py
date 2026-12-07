"""Tall 5-tier open triangular corner bookshelf 620x620x1840 mm."""
import sand3d as s3d

WAL = ("walnut", "#5C3B22")
SHELF_Z = (90, 430, 770, 1110, 1450)


def build():
    parts = []
    # Twin perpendicular back panels at +X / +Y (staggered in the corner)
    px = s3d.material(s3d.box("back_panel_x", 22, 620, 1840), *WAL)
    px = s3d.at(px, x=299, z=0)
    py = s3d.material(s3d.box("back_panel_y", 594, 22, 1840), *WAL)
    py = s3d.at(py, x=-13, y=299, z=0)
    parts += [px, py]
    # Right-triangle shelves; legs embed in the panels, hypotenuse reaches -310
    tri = s3d.poly([(0, 0), (-606, 0), (0, -606)], chamfer=8)
    for i, zt in enumerate(SHELF_Z):
        sh = s3d.material(s3d.extrude("tri_shelf_%d" % i, tri, 22), *WAL)
        sh = s3d.at(sh, x=296, y=296, z=zt - 22)
        parts.append(sh)
    cap = s3d.material(s3d.extrude("top_cap", tri, 22), *WAL)
    cap = s3d.at(cap, x=296, y=296, z=1814)
    parts.append(cap)
    return s3d.assembly("bookshelf_corner_5tier_walnut", *parts)
