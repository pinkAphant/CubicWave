"""Interlocking orange water-filled road barrier with fill plug and hinge lugs."""
import sand3d as s3d

ORANGE = ("plastic", "#E86824")
WHITE = ("plastic", "#F2F2EE")
DARK = ("plastic", "#24282C")


def build():
    parts = []
    # Hollow blow-molded water-filled barrier wall (1840 x 520 x 820)
    outer = s3d.at(s3d.material(s3d.box("barrier_outer", 1840, 520, 820), *ORANGE), z=0)
    cavity = s3d.at(s3d.box("barrier_cavity", 1720, 400, 700), z=60)
    parts.append(s3d.cut(outer, cavity))

    # Top fill plug seated on top at z=820..860
    with s3d.facets(8):
        plug = s3d.at(s3d.material(s3d.cylinder("fill_plug", 90, 40), *DARK), x=-760, z=820)
        parts.append(plug)

    # End pin-hinge lugs on -X end (flush at x=-920)
    for i, ly in enumerate((-220, 220)):
        lug = s3d.at(s3d.material(s3d.box(f"hinge_lug_{i}", 40, 60, 120), *DARK), x=-900, y=ly, z=620)
        parts.append(lug)

    # Reflective white stripe band across front face
    stripe = s3d.at(s3d.material(s3d.box("reflective_stripe", 1760, 12, 140), *WHITE), y=-254, z=520)
    parts.append(stripe)

    return s3d.assembly("roadside_water_filled_barricade", *parts)
