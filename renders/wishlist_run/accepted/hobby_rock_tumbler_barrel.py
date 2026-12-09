"""Dual-roller hobby rock tumbler with rubber barrel."""
import sand3d as s3d

BLUE = ("painted_metal", "#2A68C8")
STEEL = ("steel", "#8E949C")
RUBBER = ("rubber", "#1E2024")
BRASS = ("brass", "#D9AC3C")


def build():
    parts = []
    # Twin motor housings seated at z=0
    for side, mx in [("left", -82), ("right", 82)]:
        parts.append(s3d.at(s3d.material(s3d.box(f"motor_housing_{side}", 76, 190, 110), *BLUE), x=mx, z=0))

    # Twin steel drive shafts
    with s3d.facets(8):
        for side, mx in [("left", -44), ("right", 44)]:
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"drive_shaft_{side}", 24, 120), *STEEL), x=mx, z=110))

    # Central hexagonal rubber tumbler barrel + brass lid knob
    with s3d.facets(6):
        parts.append(s3d.at(s3d.material(s3d.cylinder("tumbler_barrel", 140, 150), *RUBBER), z=100))
        parts.append(s3d.at(s3d.material(s3d.cylinder("brass_lid_knob", 44, 24), *BRASS), z=250))

    return s3d.assembly("hobby_rock_tumbler_barrel", *parts)
