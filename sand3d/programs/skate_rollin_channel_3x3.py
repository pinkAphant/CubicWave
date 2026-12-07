"""skate_rollin_channel_3x3 — 3000 x 3000 x 3000 THPS1 Warehouse Roll-In Chute & Secret Room Arch.

Full 3000 mm storey height: two flanking 600 mm wide vert quarter-pipes with an
open 1800 mm center roll-in chute descending from z = 3000 (y = +900) down to the
200 mm floor slab (y = -1300), bridged overhead by a glass-and-steel secret-room
transom arch at z in [2250, 3000]! Smash through the glass or drop down the chute
at 80 km/h just like THPS1 Warehouse!
"""
import math

import sand3d as s3d

W, D, H = 3000, 3000, 3000
SLAB_H = 200
R = 2200
Y_START = -1300
Y_LIP = Y_START + R      # +900
Z_VERT = SLAB_H + R      # 2400
N_SEG = 16

CONCRETE = ("concrete", "#d8d4c8")
SLATE = ("painted_metal", "#23282d")
GLASS = ("glass", "#38bdf8")
ORANGE = ("painted_metal", "#d85a2a")
COPING = ("chrome", "#c8d0d8")

PIECE_META = {
    "colliderMode": "trimesh",
    "no_collider": ["secret_room_glass", "hazard_header"],
    "roles": {
        "chute_ramp": "skate_transition",
        "cheek_wall_l": "skate_wall",
        "cheek_wall_r": "skate_wall",
        "arch_lintel": "wall",
        "secret_room_glass": "glass_breakable",
        "hazard_header": "trim",
    },
}


def _chute_profile():
    # Smooth S-curve / steep roll-in from z = 2200 at y = +900 down to z = 200 at y = -1300,
    # while the outer deck behind y in [900, 1500] sits at z = 2200 (under the secret room floor/arch!)
    pts = [(0, -D / 2), (0, D / 2), (2200, D / 2), (2200, Y_LIP)]
    for i in range(1, N_SEG):
        t = i / N_SEG
        y = Y_LIP - (Y_LIP - Y_START) * t
        # Cosine roll-in: tangent at BOTH top deck (z=2200) and bottom floor (z=200)!
        z = SLAB_H + (2200 - SLAB_H) * 0.5 * (1.0 + math.cos(math.pi * t))
        pts.append((round(z, 3), round(y, 3)))
    pts.extend([(SLAB_H, Y_START), (SLAB_H, -D / 2)])
    return pts


def _wing_vert_profile():
    pts = [(0, -D / 2), (0, D / 2), (H, D / 2), (H, Y_LIP), (Z_VERT, Y_LIP)]
    for i in range(1, N_SEG):
        ang = (math.pi / 2.0) * (1.0 - i / N_SEG)
        y = Y_START + R * math.sin(ang)
        z = SLAB_H + R * (1.0 - math.cos(ang))
        pts.append((round(z, 3), round(y, 3)))
    pts.extend([(SLAB_H, Y_START), (SLAB_H, -D / 2)])
    return pts


def build():
    # Center 1800 mm smooth cosine roll-in chute (tangent at top z=2200 and bottom z=200)
    chute = s3d.at(s3d.extrude("chute_ramp", s3d.poly(_chute_profile()), 1800),
                   ry=-90, x=900)
    s3d.material(chute, *CONCRETE)

    # Left & Right 600 mm full-height 3000 mm vert walls framing the channel gap
    wing_l = s3d.at(s3d.extrude("cheek_wall_l", s3d.poly(_wing_vert_profile()), 600),
                    ry=-90, x=-900)
    wing_r = s3d.at(s3d.extrude("cheek_wall_r", s3d.poly(_wing_vert_profile()), 600),
                    ry=-90, x=1500)
    s3d.material(wing_l, *CONCRETE)
    s3d.material(wing_r, *CONCRETE)

    # Overhead steel transom beam at z in [2800, 3000] + breakable cyan glass bay (z in [2200, 2800])
    lintel = s3d.material(
        s3d.at(s3d.box("arch_lintel", 1800, 600, 200), y=1200, z=2800),
        *SLATE)
    glass = s3d.material(
        s3d.at(s3d.box("secret_room_glass", 1760, 40, 600), y=940, z=2200),
        *GLASS, opacity=0.38)
    hazard = s3d.material(
        s3d.at(s3d.box("hazard_header", 1800, 600, 48), y=1200, z=2752),
        *ORANGE)

    return s3d.assembly("skate_rollin_channel_3x3", chute, wing_l, wing_r,
                        lintel, glass, hazard)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/skate_rollin_channel_3x3.glb")
