"""Octagonal stone courtyard fountain with floating candles seated at z=0."""
import sand3d as s3d

MARBLE = ("marble", "#D6CFC2")
WATER = ("water", "#5BB8D4")
FLAME = ("light", "#FFAA33")


def build():
    parts = []
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("fountain_plinth", 1600, 120), *MARBLE), z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("fountain_basin", 1480, 320), *MARBLE), z=120))
        parts.append(s3d.at(s3d.material(s3d.cylinder("fountain_water", 1320, 220), *WATER), z=220))
        parts.append(s3d.at(s3d.material(s3d.cylinder("fountain_pedestal", 260, 480), *MARBLE), z=440))
        parts.append(s3d.at(s3d.material(s3d.cylinder("fountain_upper_bowl", 620, 140), *MARBLE), z=920))
        parts.append(s3d.at(s3d.material(s3d.cylinder("fountain_upper_water", 520, 90), *WATER), z=980))
        parts.append(s3d.at(s3d.material(s3d.cylinder("fountain_crown", 120, 80), *FLAME), z=1070))
    return s3d.assembly("wf_holi_courtyard_fountain", *parts)
