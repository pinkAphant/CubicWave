"""skate_volcano_tri_3m — 3000 x 2598.076 x 1500 C12 3-Sided Triangular Volcano / Pyramid Hip.

An equilateral triangle C12 bay (3000 mm edges, h = 1500 * sqrt(3) = 2598.076 mm)
whose three faces each sweep upward from the 200 mm C12 slab floor along a curved
volcano transition to a central triangular table-top launch deck at z = 1500 mm,
crowned by a triangular steel coping ring. Snap 6 of these in a ring and you get a
3-meter-wide hexagonal mega-volcano in the middle of any C12 bowl!
"""
import math

import sand3d as s3d

SIDE, H = 3000, 1500
TRI_H = 1500 * math.sqrt(3)      # 2598.076211353316 mm
SLAB_H = 200

CONCRETE = ("concrete", "#d8d4c8")
ORANGE = ("painted_metal", "#d85a2a")
COPING = ("chrome", "#c8d0d8")

PIECE_META = {
    "colliderMode": "trimesh",
    "no_collider": ["volcano_badge"],
    "roles": {
        "volcano_base": "skate_slab",
        "volcano_cone": "skate_transition",
        "volcano_cap": "grind_coping",
        "volcano_badge": "trim",
    },
}


def _tri_poly(side):
    h = 0.5 * side * math.sqrt(3)
    return s3d.poly([(-side / 2.0, -h / 2.0), (side / 2.0, -h / 2.0), (0.0, h / 2.0)])


def build():
    # Base equilateral triangle slab (exact 3000 x 2598.076 x 200)
    base = s3d.material(s3d.extrude("volcano_base", _tri_poly(SIDE), SLAB_H), *CONCRETE)

    # Stepped/Wait: let's build a smooth multi-tier frustum stack or 3-way wedge intersect
    # so the 3 hip edges are razor-sharp and concave-kicked!
    # Lower kick tier (z = 200..650, side 2500 -> 1700) + upper steep tier (z = 650..1450, side 1700 -> 960)
    t1 = s3d.at(s3d.extrude("tier1", _tri_poly(2300), 380), z=SLAB_H)
    s3d.chamfer(t1, 180, "top side")
    t2 = s3d.at(s3d.extrude("tier2", _tri_poly(1760), 460), z=SLAB_H + 380)
    s3d.chamfer(t2, 180, "top side")
    t3 = s3d.at(s3d.extrude("tier3", _tri_poly(1260), 410), z=SLAB_H + 840)
    s3d.chamfer(t3, 140, "top side")
    cone = s3d.join(t1, t2, t3)
    s3d.material(cone, *CONCRETE)

    # Top steel coping lip plate (z = 1450..1492) + orange badge (z = 1492..1500)
    cap = s3d.material(s3d.at(s3d.extrude("volcano_cap", _tri_poly(940), 42), z=H - 50), *COPING)
    s3d.chamfer(cap, 10, "top side")

    badge = s3d.material(
        s3d.at(s3d.extrude("volcano_badge", _tri_poly(620), 8), z=H - 8),
        *ORANGE)

    return s3d.assembly("skate_volcano_tri_3m", base, cone, cap, badge)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/skate_volcano_tri_3m.glb")
