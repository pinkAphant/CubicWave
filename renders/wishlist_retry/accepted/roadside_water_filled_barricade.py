"""Interlocking orange water-filled road barrier with fill plug and hinge lugs."""
import sand3d as s3d

ORANGE = ("plastic", "#E86824")
BLACK = ("plastic", "#22252A")


def build():
    parts = []
    with s3d.facets(8):
        body = s3d.at(s3d.material(s3d.box("barrier_body", 1800, 420, 820), *ORANGE), z=0)
        body = s3d.chamfer(body, 45)
        parts.append(body)
        plug = s3d.at(s3d.material(s3d.cylinder("fill_plug", 120, 40), *BLACK), x=0, z=820)
        parts.append(plug)
        for sx in (-880, 880):
            parts.append(s3d.at(s3d.material(s3d.box(f"pin_lug_{sx}", 80, 120, 160), *ORANGE), x=sx, z=620))
    return s3d.assembly("roadside_water_filled_barricade", *parts)
