"""skate_bowl_hip_sq_3x3 — 3000 x 3000 x 1500 THPS 90-degree Outside Bowl Hip / Volcano Corner.

The dual to skate_bowl_corner_sq_3x3: where two quarter-pipes meet at an OUTSIDE
90-degree corner (so you air across the hip at 45 degrees!). Built as the intersection
of two perpendicular quarter-pipe sweeps (+Y and +X), crowned by an L-shaped
galvanized steel coping corner (600 x 600 mm top deck in [+600..+1500]) and
pool-cyan mosaic tile wrap.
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
    "no_collider": ["hip_tile_y", "hip_tile_x"],
    "roles": {
        "hip_body": "skate_transition",
        "hip_coping_y": "grind_coping",
        "hip_coping_x": "grind_coping",
        "hip_tile_y": "trim",
        "hip_tile_x": "trim",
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
    wing_y = s3d.at(s3d.extrude("hip_body", s3d.poly(_profile_pts_y()), W),
                    ry=-90, x=W / 2)
    wing_x = s3d.at(s3d.extrude("wing_x", s3d.poly(_profile_pts_x()), D),
                    rx=90, y=D / 2)
    body = s3d.intersect(s3d.material(wing_y, *CONCRETE), wing_x)
    body = s3d.material(body, *CONCRETE)

    # Top deck occupies x in [600, 1500], y in [600, 1500] (900 x 900 mm corner deck)
    deck_span = W / 2 - Y_LIP - 8   # 892 mm
    coping_y = s3d.material(
        s3d.at(s3d.extrude("hip_coping_y", s3d.polygon(12, 60), deck_span),
               ry=90, x=Y_LIP + 4, y=Y_LIP - 6, z=H - 30),
        *COPING)
    coping_x = s3d.material(
        s3d.at(s3d.extrude("hip_coping_x", s3d.polygon(12, 60), deck_span),
               rx=-90, x=Y_LIP - 6, y=Y_LIP + 4, z=H - 30),
        *COPING)

    tile_y = s3d.material(
        s3d.at(s3d.box("hip_tile_y", deck_span - 20, 36, 110),
               x=(Y_LIP + W / 2) / 2, y=Y_LIP - 24, z=H - 150),
        *POOL_TILE)
    tile_x = s3d.material(
        s3d.at(s3d.box("hip_tile_x", 36, deck_span - 20, 110),
               x=Y_LIP - 24, y=(Y_LIP + D / 2) / 2, z=H - 150),
        *POOL_TILE)

    return s3d.assembly("skate_bowl_hip_sq_3x3", body, coping_y, coping_x, tile_y, tile_x)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/skate_bowl_hip_sq_3x3.glb")
