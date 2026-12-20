"""sd_tombstone_tilted_obelisk_spire — 420x420x1280 mm tilted cemetery obelisk.

Cracked 420x420x220 mm `concrete` (#66696B) base block supporting a 6-degree
tilted tapered square `rock` (#75787B) obelisk shaft with a faceted pyramidion
cap (`s3d.facets(4)`) and bronze plaque.
"""
import sand3d as s3d

CONCRETE = ("concrete", "#66696B")
ROCK = ("rock", "#75787B")
BRONZE = ("copper", "#8A5A33")

BASE_H = 220
SHAFT_H = 880
CAP_H = 180


def build():
    base = s3d.material(s3d.box("obelisk_base", 420, 420, BASE_H), *CONCRETE)
    base = s3d.chamfer(base, 12)

    with s3d.facets(4):
        shaft = s3d.material(s3d.cone("obelisk_shaft", 260, SHAFT_H, d2=190), *ROCK)
        shaft = s3d.at(shaft, z=BASE_H, rx=6)
        cap = s3d.material(s3d.cone("pyramidion_cap", 190, CAP_H, d2=0), *ROCK)
        cap = s3d.at(cap, z=BASE_H + SHAFT_H - 10, rx=6)

    plaque = s3d.material(s3d.box("bronze_plaque", 150, 16, 110), *BRONZE)
    plaque = s3d.at(plaque, y=-118, z=320, rx=6)

    return s3d.assembly("sd_tombstone_tilted_obelisk_spire", base, shaft, cap, plaque)
