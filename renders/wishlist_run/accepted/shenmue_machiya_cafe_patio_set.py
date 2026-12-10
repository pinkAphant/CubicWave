"""Charred yakisugi and shoji-paper machiya cafe patio set (850x1400x1600 mm)."""
import sand3d as s3d

YAKISUGI = ("walnut", "#262528")
SHOJI = ("light", "#f2ead8")
LEAF = ("leaf", "#3a6b35")
POT = ("ceramic", "#4a3b32")


def build():
    parts = []
    # Slatted pergola post + overhead beam
    parts.append(s3d.at(s3d.material(s3d.box("pergola_post", 90, 90, 1600), *YAKISUGI), x=-375, y=600, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("pergola_beam", 850, 90, 80), *YAKISUGI), x=0, y=600, z=1520))
    parts.append(s3d.at(s3d.material(s3d.box("pergola_arm", 90, 1400, 70), *YAKISUGI), x=-375, y=0, z=1530))
    # Low bench with shoji-paper backrest
    parts.append(s3d.at(s3d.material(s3d.box("bench_seat", 850, 420, 60), *YAKISUGI), x=0, y=420, z=340))
    parts.append(s3d.at(s3d.material(s3d.box("bench_leg_l", 70, 360, 340), *YAKISUGI), x=-350, y=420, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("bench_leg_r", 70, 360, 340), *YAKISUGI), x=350, y=420, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("shoji_backrest", 810, 40, 520), *SHOJI), x=0, y=600, z=400))
    # Potted shrub
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("shrub_pot", 260, 280), *POT), x=290, y=-480, z=0))
        parts.append(s3d.at(s3d.material(s3d.sphere("shrub_leaf", 340), *LEAF), x=290, y=-480, z=240))
    return s3d.assembly("shenmue_machiya_cafe_patio_set", *parts)
