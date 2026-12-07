"""wall_concrete_precast_barbed_3m — 3000x560x3100 mm fortified C12 precast compound wall.

Concrete H-piers and four stacked horizontal wall slabs (z=0..2550) crowned by three steel
V-arms whose posts meet a single continuous faceted brushed_steel concertina coil
(d=480 wire helix) spanning x=-1480..+1480 at z=2620..3100.
"""
import math

import sand3d as s3d

CONCRETE = ("concrete", "#9a9da1")
CONCRETE_D = ("concrete", "#84878b")
STEEL = ("steel", "#4a4f55")
WIRE = ("brushed_steel", "#9aa2ab")

PIECE_META = {
    "dynamic_root": False,
    "root_node": "pier_west",
    "mass_kg": {"pier_west": 900.0},
    "root_extras": {"propRole": "compound_wall_barbed", "socketType": "wall", "contactDots": []},
}

COIL_R = 230
COIL_Z = 2861
PITCH = 332.5  # coil dips to its bottom exactly over each V-arm post


def coil_path():
    pts = []
    n = 54
    for i in range(n + 1):
        x = -1480 + 2960.0 * i / n
        th = math.radians(-90 + 360.0 * x / PITCH)
        pts.append((x, COIL_R * math.cos(th), COIL_Z + COIL_R * math.sin(th)))
    return pts


def build():
    parts = []
    for name, xc in (("pier_west", -1330), ("pier_east", 1330)):
        parts.append(s3d.material(s3d.at(s3d.box(name, 340, 340, 2550), x=xc, z=0), *CONCRETE))
    parts.append(s3d.material(s3d.at(s3d.box("plinth_beam", 2320, 300, 300), z=0), *CONCRETE_D))
    for i in range(4):
        parts.append(s3d.material(s3d.at(s3d.box(f"wall_slab_{i}", 2400, 200, 540), z=300 + i * 540), *CONCRETE))
    cap = s3d.extrude("rain_coping", s3d.poly([(-170, 0), (170, 0), (170, 30), (0, 90), (-170, 30)]), 2320)
    parts.append(s3d.material(s3d.at(cap, rx=90, rz=90, x=-1160, y=0, z=2460), *CONCRETE_D))

    # three steel V-arms: post under the coil's low point plus two splayed riser bars
    for i, xc in enumerate((-1330, 0, 1330)):
        z0 = 2550 if xc else 2520
        parts.append(s3d.material(s3d.at(s3d.box(f"arm_{i}_post", 80, 80, 2630 - z0), x=xc, z=z0), *STEEL))
        for j, sign in enumerate((-1, 1)):
            pts = [(sign * 20, 2610), (sign * 50, 2610), (sign * 280, 2880), (sign * 250, 2880)]
            if sign < 0:
                pts.reverse()
            riser = s3d.extrude(f"arm_{i}_riser_{j}", s3d.poly(pts), 30)
            parts.append(s3d.material(s3d.at(riser, rx=90, rz=90, x=xc - 15, y=0, z=0), *STEEL))

    with s3d.facets(6):
        parts.append(s3d.material(s3d.wire("concertina_coil", coil_path(), 18), *WIRE))
    return s3d.assembly("wall_concrete_precast_barbed_3m", *parts)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d_hf/wall_concrete_precast_barbed_3m.glb")
