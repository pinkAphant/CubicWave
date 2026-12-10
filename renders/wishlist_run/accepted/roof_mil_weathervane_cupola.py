"""Rooftop industrial military_od weathervane cupola seated at z=0."""
import sand3d as s3d

OLIVE = ("painted_metal", "#4E5D3C")
GUNMETAL = ("steel", "#3A3F45")
BRASS = ("brass", "#C99A3B")


def build():
    parts = []
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("cupola_base", 900, 120), *GUNMETAL), z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("cupola_drum", 620, 680), *OLIVE), z=120))
        parts.append(s3d.at(s3d.material(s3d.cone("cupola_roof", 760, 420, d2=60), *GUNMETAL), z=800))
        parts.append(s3d.at(s3d.material(s3d.cylinder("vane_mast", 44, 630), *GUNMETAL), z=1220))
    parts.append(s3d.at(s3d.material(s3d.box("vane_cross_ns", 420, 24, 24), *GUNMETAL), z=1520))
    parts.append(s3d.at(s3d.material(s3d.box("vane_cross_ew", 24, 420, 24), *GUNMETAL), z=1520))
    parts.append(s3d.at(s3d.material(s3d.box("vane_arrow", 560, 24, 24), *BRASS), z=1720))
    parts.append(s3d.at(s3d.material(s3d.wedge("vane_arrowhead", 120, 24, 120), *BRASS), x=280, z=1670))
    return s3d.assembly("roof_mil_weathervane_cupola", *parts)
