"""skate_qp_3x3 — 3000 x 3000 x 1500 C12 Quarter-Pipe (half-storey transition).

True circular 16-segment transition (R = 1300 mm) tangent to the 200 mm C12 slab
deck at y = -700, rising to z = 1500 at y = +600 with a 900 mm rear platform deck
(y in [600, 1500]), pool-cyan coping mosaic band, and 60 mm galvanized steel
coping tube at the lip. Trimesh collider so vehicle wheels and skaters carve the
concave transition cleanly.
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
    "no_collider": ["pool_tile_band"],
    "roles": {
        "ramp_body": "skate_transition",
        "coping_bar": "grind_coping",
        "pool_tile_band": "trim",
    },
}


def _profile_pts():
    pts = [(0, -D / 2), (0, D / 2), (H, D / 2), (H, Y_LIP)]
    for i in range(1, N_SEG):
        ang = (math.pi / 2.0) * (1.0 - i / N_SEG)
        y = Y_START + R * math.sin(ang)
        z = SLAB_H + R * (1.0 - math.cos(ang))
        pts.append((round(z, 3), round(y, 3)))
    pts.extend([(SLAB_H, Y_START), (SLAB_H, -D / 2)])
    return pts


def build():
    # Extrude 2D (z, y) profile along Z by W, then ry=-90 maps local +X -> -Z, local +Z -> -X
    # Instead, build in (y, z) and rotate rx=90, rz=90 so x in [-1500, 1500], y in [-1500, 1500], z in [0, 1500]
    body = s3d.at(s3d.extrude("ramp_body", s3d.poly(_profile_pts()), W),
                  ry=-90, x=W / 2)
    body = s3d.material(body, *CONCRETE)
    # Expansion seam grooves on flat apron and top deck
    grooves = [
        s3d.at(s3d.box("g_front", W + 40, 24, 10), y=-1100, z=SLAB_H - 8),
        s3d.at(s3d.box("g_top", W + 40, 24, 10), y=1050, z=H - 8),
        s3d.at(s3d.box("g_mid_top", 24, 880, 10), x=0, y=1050, z=H - 8),
    ]
    body = s3d.cut(body, *grooves)

    # Pool-tile cyan mosaic band recessed/proud near top lip
    tile_band = s3d.material(
        s3d.at(s3d.box("pool_tile_band", W - 40, 36, 110), y=Y_LIP - 24, z=H - 150),
        *POOL_TILE)

    # Galvanized steel coping pipe along the lip (x in [-1500, 1500] at y=Y_LIP, z=H-30)
    coping = s3d.material(
        s3d.at(s3d.extrude("coping_bar", s3d.polygon(12, 60), W - 8),
               ry=90, x=-(W - 8) / 2, y=Y_LIP - 6, z=H - 30),
        *COPING)

    return s3d.assembly("skate_qp_3x3", body, coping, tile_band)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/skate_qp_3x3.glb")
