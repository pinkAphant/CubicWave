"""Interlocking Chinese lucky-knot wall medallion with brass coin center and tassels."""
import sand3d as s3d

RED = ("fabric", "#D62020")
GOLD = ("brass", "#D6A84A")

WIDTH = 460
DEPTH = 80
HEIGHT = 680


def build():
    parts = []
    # Interlocking diamond braid frame (460 x 40 x 460 at z=220)
    parts.append(s3d.at(s3d.material(s3d.box("braid_top", 460, 40, 40), *RED), z=440))
    parts.append(s3d.at(s3d.material(s3d.box("braid_bot", 460, 40, 40), *RED), z=220))
    parts.append(s3d.at(s3d.material(s3d.box("braid_left", 40, 40, 260), *RED), x=-210, z=240))
    parts.append(s3d.at(s3d.material(s3d.box("braid_right", 40, 40, 260), *RED), x=210, z=240))
    # Central brass coin medallion (d=220, y=+20 -> y=-60..+60 = 120 mm total depth)
    with s3d.facets(12):
        parts.append(s3d.at(s3d.material(s3d.cylinder("coin_center", 220, 40), *GOLD), y=20, z=340, rx=90))
    # Hanging red tassel cords and fringe tassels (z=0..220)
    for tx in (-140, 0, 140):
        parts.append(s3d.at(s3d.material(s3d.box(f"tassel_cord_{tx}", 16, 16, 120), *RED), x=tx, z=100))
        parts.append(s3d.at(s3d.material(s3d.box(f"tassel_fringe_{tx}", 44, 24, 100), *RED), x=tx, z=0))
    asm = s3d.assembly("wf_lny_auspicious_knot_plaque", *parts)
    min_z = s3d.bbox(asm, "-Z").origin[2]
    if abs(min_z) > 1e-6:
        asm = s3d.at(asm, z=-min_z)
    return asm
