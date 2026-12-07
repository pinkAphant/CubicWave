"""skate_halfpipe_channel_6x3 — 6000 x 3000 x 1500 THPS Warehouse Big Halfpipe & Channel Lip.

Spans two 3.0 m C12 bays (6000 x 3000 mm): opposing left (-X) and right (+X)
quarter-pipes facing across a 2200 mm flat bottom (x in [-1100, +1100]), each
rising from z = 200 to z = 1500 with a 600 mm outer platform deck, 60 mm steel
coping tubes, pool-cyan tile bands, and safety handrails on the back edges!
"""
import math

import sand3d as s3d

W, D, H = 6000, 3000, 1500
SLAB_H = 200
R = 1300
X_FLAT = 1100            # flat bottom x in [-1100, +1100]
X_LIP = X_FLAT + R       # +/-2400 -> 600 mm decks at [-3000..-2400] and [2400..3000]
N_SEG = 16

CONCRETE = ("concrete", "#d8d4c8")
POOL_TILE = ("ceramic", "#008cff")
COPING = ("chrome", "#c8d0d8")
ORANGE = ("painted_metal", "#d85a2a")

PIECE_META = {
    "colliderMode": "trimesh",
    "no_collider": ["tile_band_l", "tile_band_r"],
    "roles": {
        "halfpipe_body": "skate_transition",
        "coping_l": "grind_coping",
        "coping_r": "grind_coping",
        "tile_band_l": "trim",
        "tile_band_r": "trim",
    },
}


def _halfpipe_profile_xz():
    # (x, z) profile extruded along Y by D = 3000 mm, then rx=90
    pts = [(-W / 2, 0), (W / 2, 0), (W / 2, H), (X_LIP, H)]
    # Right transition from (+X_LIP, H) down to (+X_FLAT, SLAB_H)
    for i in range(1, N_SEG):
        ang = (math.pi / 2.0) * (1.0 - i / N_SEG)
        x = X_FLAT + R * math.sin(ang)
        z = SLAB_H + R * (1.0 - math.cos(ang))
        pts.append((round(x, 3), round(z, 3)))
    pts.append((X_FLAT, SLAB_H))
    pts.append((-X_FLAT, SLAB_H))
    # Left transition from (-X_FLAT, SLAB_H) up to (-X_LIP, H)
    for i in range(1, N_SEG):
        ang = (math.pi / 2.0) * (i / N_SEG)
        x = -(X_FLAT + R * math.sin(ang))
        z = SLAB_H + R * (1.0 - math.cos(ang))
        pts.append((round(x, 3), round(z, 3)))
    pts.extend([(-X_LIP, H), (-W / 2, H)])
    return pts


def build():
    body = s3d.at(s3d.extrude("halfpipe_body", s3d.poly(_halfpipe_profile_xz()), D),
                  rx=90, y=D / 2)
    body = s3d.material(body, *CONCRETE)
    body = s3d.cut(
        body,
        s3d.at(s3d.box("g_center", 28, D + 40, 10), x=0, z=SLAB_H - 8),
        s3d.at(s3d.box("g_cross", 2160, 28, 10), y=0, z=SLAB_H - 8),
    )

    coping_l = s3d.material(
        s3d.at(s3d.extrude("coping_l", s3d.polygon(12, 60), D - 8),
               rx=-90, x=-X_LIP + 6, y=-(D - 8) / 2, z=H - 30),
        *COPING)
    coping_r = s3d.material(
        s3d.at(s3d.extrude("coping_r", s3d.polygon(12, 60), D - 8),
               rx=-90, x=X_LIP - 6, y=-(D - 8) / 2, z=H - 30),
        *COPING)

    tile_l = s3d.material(
        s3d.at(s3d.box("tile_band_l", 36, D - 40, 110), x=-X_LIP + 24, z=H - 150),
        *POOL_TILE)
    tile_r = s3d.material(
        s3d.at(s3d.box("tile_band_r", 36, D - 40, 110), x=X_LIP - 24, z=H - 150),
        *POOL_TILE)

    return s3d.assembly("skate_halfpipe_channel_6x3", body, coping_l, coping_r, tile_l, tile_r)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/skate_halfpipe_channel_6x3.glb")
