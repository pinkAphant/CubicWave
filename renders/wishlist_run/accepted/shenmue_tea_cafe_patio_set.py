"""Shenmue PS2-style bamboo and dark bronze neighborhood patio set."""
import sand3d as s3d

BAMBOO = ("oak", "#b5a167")
BRONZE = ("steel", "#4a3d2e")
POT = ("ceramic", "#6b4c3a")
LEAF = ("leaf", "#3a7d44")
CUSHION = ("fabric", "#c9b892")


def build():
    parts = []
    # Slatted pergola post seated at z=0
    with s3d.facets(8):
        post_base = s3d.at(s3d.material(s3d.cylinder("pergola_post_base", 120, 60), *BRONZE), x=-320, y=520, z=0)
        post = s3d.at(s3d.material(s3d.cylinder("pergola_bamboo_post", 90, 1540), *BAMBOO), x=-320, y=520, z=60)
        parts.extend([post_base, post])

    # Pergola crossbeam and slats
    beam = s3d.at(s3d.material(s3d.box("pergola_crossbeam", 850, 80, 70), *BAMBOO), x=0, y=520, z=1530)
    parts.append(beam)
    for i in range(5):
        slat = s3d.at(s3d.material(s3d.box(f"pergola_slat_{i}", 60, 420, 30), *BAMBOO), x=-320 + i * 160, y=350, z=1560)
        parts.append(slat)

    # Low bench seated at z=0
    for bx in (-240, 240):
        for by in (180, 520):
            leg = s3d.at(s3d.material(s3d.box(f"bench_leg_{bx}_{by}", 50, 50, 340), *BRONZE), x=bx, y=by, z=0)
            parts.append(leg)
    seat = s3d.at(s3d.material(s3d.box("bench_bamboo_seat", 620, 460, 40), *BAMBOO), x=0, y=350, z=340)
    cushion = s3d.at(s3d.material(s3d.box("bench_cushion", 560, 400, 50), *CUSHION), x=0, y=350, z=380)
    backrest = s3d.at(s3d.material(s3d.box("bench_backrest", 620, 40, 380), *BAMBOO), x=0, y=560, z=380)
    parts.extend([seat, cushion, backrest])

    # Potted shrub seated at z=0
    with s3d.facets(8):
        pot = s3d.at(s3d.material(s3d.cylinder("shrub_pot", 260, 280), *POT), x=320, y=320, z=0)
        shrub = s3d.at(s3d.material(s3d.sphere("shrub_foliage", 340), *LEAF), x=320, y=320, z=240)
        parts.extend([pot, shrub])

    return s3d.assembly("shenmue_tea_cafe_patio_set", *parts)
