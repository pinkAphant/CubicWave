"""Rooftop parabolic dish microwave communications mast (1600x1600x4200mm)."""
import sand3d as s3d

MAIN = ("painted_metal", "#586068")
ACCENT = ("painted_metal", "#D8D4C8")
CONCRETE = ("concrete", "#787A74")
STEEL = ("steel", "#2E3238")
BEACON = ("light", "#48E8FF")


def build():
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box("foundation_pad", 1600, 1600, 260), *CONCRETE), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("transceiver_box", 680, 520, 740), *MAIN), y=240, z=260))
    with s3d.facets(12):
        parts.append(s3d.at(s3d.material(s3d.cylinder("mast_column", 220, 3640), *MAIN), z=260))
        parts.append(s3d.at(s3d.material(s3d.dome("dish_1", 1120, 320), *ACCENT), y=-220, z=2800, rx=78))
        parts.append(s3d.at(s3d.material(s3d.sphere("top_beacon", 140), *BEACON), z=3880))
    return s3d.assembly("radio_tower_parabolic_dish", *parts)
