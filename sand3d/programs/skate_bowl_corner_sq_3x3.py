"""skate_bowl_corner_sq_3x3 — 3000 x 3000 x 1500 C12 90-degree Inside Bowl Pocket.

Connects two perpendicular skate_qp_3x3 quarter-pipes (+X and +Y walls) at a
90-degree corner. Built by joining two perpendicular quarter-pipe extrudes so
the inner crease forms a clean hip/bowl pocket tangent to the 200 mm floor slab
at (-700, -700), with L-shaped steel coping along x = +600 and y = +600 and
pool-cyan corner tile mosaic.
"""
import math

import sand3d as s3d

W, D, H = 3000, 3000, 1500
SLAB_H = 200
R = 1300
Y_START = -700
Y_LIP = Y_START + R      # +600
N_SEG = 16

CONCRETE = ("concrete", "#d8d4c8")
POOL_TILE = ("ceramic", "#008cff")
COPING = ("chrome", "#c8d0d8")

PIECE_META = {
    "colliderMode": "trimesh",
    "no_collider": ["pool_tile_y", "pool_tile_x"],
    "roles": {
        "bowl_corner_body": "skate_transition",
        "coping_y": "grind_coping",
        "coping_x": "grind_coping",
        "pool_tile_y": "trim",
        "pool_tile_x": "trim",
    },
}


def _profile_pts_y():
    pts = [(0, -D / 2), (0, D / 2), (H, D / 2), (H, Y_LIP)]
    for i in range(1, N_SEG):
        ang = (math.pi / 2.0) * (1.0 - i / N_SEG)
        y = Y_START + R * math.sin(ang)
        z = SLAB_H + R * (1.0 - math.cos(ang))
        pts.append((round(z, 3), round(y, 3)))
    pts.extend([(SLAB_H, Y_START), (SLAB_H, -D / 2)])
    return pts


def _profile_pts_x():
    pts = [(-W / 2, 0), (W / 2, 0), (W / 2, H), (Y_LIP, H)]
    for i in range(1, N_SEG):
        ang = (math.pi / 2.0) * (1.0 - i / N_SEG)
        x = Y_START + R * math.sin(ang)
        z = SLAB_H + R * (1.0 - math.cos(ang))
        pts.append((round(x, 3), round(z, 3)))
    pts.extend([(Y_START, SLAB_H), (-W / 2, SLAB_H)])
    return pts


def build():
    # Wing Y: rises toward +Y, extruded along X in [-1500, 1500]
    wing_y = s3d.at(s3d.extrude("bowl_corner_body", s3d.poly(_profile_pts_y()), W),
                    ry=-90, x=W / 2)
    # Wing X: rises toward +X, extruded along Y in [-1500, 1500]
    wing_x = s3d.at(s3d.extrude("wing_x", s3d.poly(_profile_pts_x()), D),
                    rx=90, y=D / 2)
    body = s3d.join(wing_y, wing_x)
    body = s3d.material(body, *CONCRETE)

    # L-shaped coping along the inner corner lip (y = +600 for x in [-1500, 600],
    # and x = +600 for y in [-1500, 600])
    span = Y_LIP - (-W / 2) - 4   # 2096 mm
    coping_y = s3d.material(
        s3d.at(s3d.extrude("coping_y", s3d.polygon(12, 60), span),
               ry=90, x=-W / 2 + 4, y=Y_LIP - 6, z=H - 30),
        *COPING)
    coping_x = s3d.material(
        s3d.at(s3d.extrude("coping_x", s3d.polygon(12, 60), span),
               rx=-90, x=Y_LIP - 6, y=-D / 2 + 4, z=H - 30),
        *COPING)

    tile_y = s3d.material(
        s3d.at(s3d.box("pool_tile_y", span - 20, 36, 110),
               x=(-W / 2 + Y_LIP) / 2, y=Y_LIP - 24, z=H - 150),
        *POOL_TILE)
    tile_x = s3d.material(
        s3d.at(s3d.box("pool_tile_x", 36, span - 20, 110),
               x=Y_LIP - 24, y=(-D / 2 + Y_LIP) / 2, z=H - 150),
        *POOL_TILE)

    return s3d.assembly("skate_bowl_corner_sq_3x3", body, coping_y, coping_x, tile_y, tile_x)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/skate_bowl_corner_sq_3x3.glb")
