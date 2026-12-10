"""Faded mustard and burgundy neighborhood cafe patio with slatted pergola."""
import sand3d as s3d

MUSTARD = ("concrete", "#D4A84F")
BURGUNDY = ("painted_metal", "#7A2626")
WOOD = ("oak", "#8C5A32")
LEAF = ("leaf", "#3E7A3E")
POT = ("ceramic", "#A65438")


def build():
    parts = []
    # Slatted pergola post and overhead beams at z=0
    parts.append(s3d.at(s3d.material(s3d.box("pergola_post", 90, 90, 2100), *WOOD), x=-375, y=655, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("pergola_beam_f", 850, 80, 80), *BURGUNDY), y=655, z=2020))
    parts.append(s3d.at(s3d.material(s3d.box("pergola_beam_l", 80, 1400, 80), *BURGUNDY), x=-375, z=2020))
    for sy in (-480, -160, 160, 480):
        parts.append(s3d.at(s3d.material(s3d.box(f"pergola_slat_{sy}", 850, 40, 30), *WOOD), y=sy, z=2070))

    # Low bench seated at z=0
    parts.append(s3d.at(s3d.material(s3d.box("bench_seat", 850, 420, 60), *MUSTARD), y=440, z=380))
    parts.append(s3d.at(s3d.material(s3d.box("bench_back", 850, 60, 420), *BURGUNDY), y=620, z=440))
    parts.append(s3d.at(s3d.material(s3d.box("bench_leg_l", 60, 360, 380), *WOOD), x=-365, y=440, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("bench_leg_r", 60, 360, 380), *WOOD), x=365, y=440, z=0))

    # Potted shrub at z=0
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("shrub_pot", 260, 280), *POT), x=290, y=-520, z=0))
        parts.append(s3d.at(s3d.material(s3d.sphere("shrub_leaf", 340), *LEAF), x=290, y=-520, z=240))

    return s3d.assembly("shenmue_arcade_cafe_patio_set", *parts)
