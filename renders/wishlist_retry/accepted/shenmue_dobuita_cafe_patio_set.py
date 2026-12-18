"""Weathered cedar and slate Dobuita cafe patio with slatted pergola and shrub."""
import sand3d as s3d

CEDAR = ("oak", "#6E472B")
SLATE = ("rock", "#3B424C")
LEAF = ("leaf", "#3A7038")
POT = ("ceramic", "#8C4E38")

WIDTH = 850
DEPTH = 1400
HEIGHT = 1600


def build():
    parts = []
    # Slate patio base seated at z=0
    patio = s3d.at(s3d.material(s3d.box("slate_patio_base", WIDTH, DEPTH, 40), *SLATE), z=0)
    parts.append(patio)

    # Weathered cedar pergola posts and slatted roof
    for px in (-360, 360):
        for py in (-620, 620):
            post = s3d.at(s3d.material(s3d.box(f"cedar_post_{px}_{py}", 70, 70, 1520), *CEDAR), x=px, y=py, z=40)
            parts.append(post)

    beam_l = s3d.at(s3d.material(s3d.box("pergola_beam_left", 60, 1360, 60), *CEDAR), x=-360, z=1520)
    beam_r = s3d.at(s3d.material(s3d.box("pergola_beam_right", 60, 1360, 60), *CEDAR), x=360, z=1520)
    parts.extend([beam_l, beam_r])
    for sy in range(-600, 601, 200):
        slat = s3d.at(s3d.material(s3d.box(f"pergola_slat_{sy}", 850, 40, 30), *CEDAR), y=sy, z=1570)
        parts.append(slat)

    # Low cedar bench along left side
    bench_seat = s3d.at(s3d.material(s3d.box("cedar_bench_seat", 340, 1100, 40), *CEDAR), x=-240, z=380)
    bench_leg_f = s3d.at(s3d.material(s3d.box("bench_leg_front", 280, 40, 340), *CEDAR), x=-240, y=-480, z=40)
    bench_leg_b = s3d.at(s3d.material(s3d.box("bench_leg_back", 280, 40, 340), *CEDAR), x=-240, y=480, z=40)
    parts.extend([bench_seat, bench_leg_f, bench_leg_b])

    # Potted shrub on right side
    with s3d.facets(8):
        pot = s3d.at(s3d.material(s3d.cylinder("shrub_pot", 240, 260), *POT), x=260, y=320, z=40)
        shrub = s3d.at(s3d.material(s3d.sphere("shrub_foliage", 320), *LEAF), x=260, y=320, z=280)
        parts.extend([pot, shrub])

    return s3d.assembly("shenmue_dobuita_cafe_patio_set", *parts)
