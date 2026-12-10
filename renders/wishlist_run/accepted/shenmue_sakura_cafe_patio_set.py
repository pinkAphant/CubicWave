"""Sakuragaoka mossy stone and aged pine cafe patio set seated at z=0."""
import sand3d as s3d

PINE = ("pine", "#7C5836")
MOSS = ("rock", "#5C6B57")
LEAF = ("leaf", "#4A7A42")
BLOSSOM = ("bark", "#8C5A3C")


def build():
    parts = []
    # Slatted pergola post + overhead beams
    parts.append(s3d.at(s3d.material(s3d.box("pergola_post", 90, 90, 1600), *PINE), x=-380, y=660, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("pergola_beam", 850, 80, 70), *PINE), x=0, y=660, z=1530))
    parts.append(s3d.at(s3d.material(s3d.box("pergola_slat_1", 60, 1400, 40), *PINE), x=-280, y=0, z=1560))
    parts.append(s3d.at(s3d.material(s3d.box("pergola_slat_2", 60, 1400, 40), *PINE), x=280, y=0, z=1560))

    # Low mossy stone bench
    parts.append(s3d.at(s3d.material(s3d.box("bench_seat", 850, 380, 60), *MOSS), x=0, y=420, z=380))
    parts.append(s3d.at(s3d.material(s3d.box("bench_leg_l", 80, 320, 380), *MOSS), x=-340, y=420, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("bench_leg_r", 80, 320, 380), *MOSS), x=340, y=420, z=0))

    # Potted shrub
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("shrub_pot", 260, 240), *MOSS), x=280, y=-480, z=0))
        parts.append(s3d.at(s3d.material(s3d.sphere("shrub_leaf", 340), *LEAF), x=280, y=-480, z=220))
        parts.append(s3d.at(s3d.material(s3d.sphere("shrub_blossom", 140), *BLOSSOM), x=220, y=-540, z=440))

    return s3d.assembly("shenmue_sakura_cafe_patio_set", *parts)
