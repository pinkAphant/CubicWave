"""skate_bowl_corner_tri_3m — 3000 x 2598.076 x 1500 C12 60-degree Triangle Bowl Wedge.

The Kolmogorov C12 honeycomb skate piece: an equilateral triangle footprint
(3000 mm edges, h = 1500 * sqrt(3) = 2598.076 mm) whose cross-section matches
skate_qp_3x3 along its front base edge (-Y) and rises along a circular transition
toward its rear deck / apex (+Y). Snap 6 of these with square quarter-pipes on
the C12 lattice to build 30/60-degree snake runs, hexagonal volcano hips, and
dodecagonal clover bowls with zero seam drift!
"""
import math

import sand3d as s3d

SIDE, H = 3000, 1500
TRI_H = 1500 * math.sqrt(3)      # 2598.076211353316 mm
SLAB_H = 200
R = 1300
Y_START = -700
Y_LIP = Y_START + R              # +600
N_SEG = 16

CONCRETE = ("concrete", "#d8d4c8")
POOL_TILE = ("ceramic", "#008cff")
COPING = ("chrome", "#c8d0d8")

PIECE_META = {
    "colliderMode": "trimesh",
    "no_collider": ["tri_pool_tile"],
    "roles": {
        "tri_bowl_body": "skate_transition",
        "tri_coping": "grind_coping",
        "tri_pool_tile": "trim",
    },
}


def _profile_pts():
    pts = [(0, -TRI_H / 2), (0, TRI_H / 2), (H, TRI_H / 2), (H, Y_LIP)]
    for i in range(1, N_SEG):
        ang = (math.pi / 2.0) * (1.0 - i / N_SEG)
        y = Y_START + R * math.sin(ang)
        z = SLAB_H + R * (1.0 - math.cos(ang))
        pts.append((round(z, 3), round(y, 3)))
    pts.extend([(SLAB_H, Y_START), (SLAB_H, -TRI_H / 2)])
    return pts


def build():
    # Exact equilateral triangle plan prism (3000 x 2598.076 x 1500)
    tri_plan = s3d.extrude(
        "tri_bowl_body",
        s3d.poly([(-SIDE / 2, -TRI_H / 2), (SIDE / 2, -TRI_H / 2), (0, TRI_H / 2)]),
        H)
    ramp_sweep = s3d.at(s3d.extrude("ramp_sweep", s3d.poly(_profile_pts()), SIDE + 40),
                        ry=-90, x=(SIDE + 40) / 2)
    body = s3d.intersect(s3d.material(tri_plan, *CONCRETE), ramp_sweep)
    body = s3d.material(body, *CONCRETE)

    # At y = Y_LIP (+600), the triangle width is SIDE * (TRI_H/2 - Y_LIP) / TRI_H
    w_lip = SIDE * (TRI_H / 2.0 - Y_LIP) / TRI_H - 120   # ~687 mm clear inside slope edges
    coping = s3d.material(
        s3d.at(s3d.extrude("tri_coping", s3d.polygon(12, 60), w_lip),
               ry=90, x=-w_lip / 2, y=Y_LIP - 6, z=H - 30),
        *COPING)
    tile_band = s3d.material(
        s3d.at(s3d.box("tri_pool_tile", w_lip - 20, 32, 100), y=Y_LIP - 22, z=H - 145),
        *POOL_TILE)

    return s3d.assembly("skate_bowl_corner_tri_3m", body, coping, tile_band)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/skate_bowl_corner_tri_3m.glb")
