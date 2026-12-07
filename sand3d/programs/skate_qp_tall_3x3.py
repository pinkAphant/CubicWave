"""skate_qp_tall_3x3 — 3000 x 3000 x 3000 C12 Vert Quarter-Pipe (full storey).

Rises from the 200 mm C12 slab floor to the full 3000 mm upper-storey level:
R = 2200 mm circular transition (y = -1300 to +900, z = 200 to 2400) + 600 mm
vertical vert wall (z = 2400 to 3000) + 600 mm top deck (y = 900 to 1500), with
galvanized steel coping and pool-cyan tile mosaic band. Lets skaters and cars
launch straight onto C12 2nd-storey roofs!
"""
import math

import sand3d as s3d

W, D, H = 3000, 3000, 3000
SLAB_H = 200
R = 2200
Y_START = -1300
Y_LIP = Y_START + R      # +900
Z_VERT = SLAB_H + R      # 2400
N_SEG = 18

CONCRETE = ("concrete", "#d8d4c8")
POOL_TILE = ("ceramic", "#008cff")
COPING = ("chrome", "#c8d0d8")

PIECE_META = {
    "colliderMode": "trimesh",
    "no_collider": ["pool_tile_band"],
    "roles": {
        "vert_body": "skate_transition",
        "coping_bar": "grind_coping",
        "pool_tile_band": "trim",
    },
}


def _profile_pts():
    pts = [(0, -D / 2), (0, D / 2), (H, D / 2), (H, Y_LIP), (Z_VERT, Y_LIP)]
    for i in range(1, N_SEG):
        ang = (math.pi / 2.0) * (1.0 - i / N_SEG)
        y = Y_START + R * math.sin(ang)
        z = SLAB_H + R * (1.0 - math.cos(ang))
        pts.append((round(z, 3), round(y, 3)))
    pts.extend([(SLAB_H, Y_START), (SLAB_H, -D / 2)])
    return pts


def build():
    body = s3d.at(s3d.extrude("vert_body", s3d.poly(_profile_pts()), W),
                  ry=-90, x=W / 2)
    body = s3d.material(body, *CONCRETE)
    body = s3d.cut(
        body,
        s3d.at(s3d.box("g_top", W + 40, 24, 10), y=1200, z=H - 8),
        s3d.at(s3d.box("g_mid", 24, 560, 10), x=0, y=1200, z=H - 8),
    )

    tile_band = s3d.material(
        s3d.at(s3d.box("pool_tile_band", W - 40, 36, 180), y=Y_LIP - 16, z=H - 220),
        *POOL_TILE)

    coping = s3d.material(
        s3d.at(s3d.extrude("coping_bar", s3d.polygon(12, 60), W - 8),
               ry=90, x=-(W - 8) / 2, y=Y_LIP - 6, z=H - 30),
        *COPING)

    return s3d.assembly("skate_qp_tall_3x3", body, coping, tile_band)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/skate_qp_tall_3x3.glb")
