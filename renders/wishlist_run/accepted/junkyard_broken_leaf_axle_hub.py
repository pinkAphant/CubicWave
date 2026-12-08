"""Salvaged rusty truck axle with broken leaf spring and single brake drum."""
import sand3d as s3d

STEEL = ("steel", "#5C4234")
DRUM = ("steel", "#464A50")

WIDTH = 1380
DEPTH = 440
HEIGHT = 380


def build():
    parts = []
    # Steel beam axle seated at z=0
    axle_beam = s3d.at(
        s3d.material(s3d.box("steel_axle_beam", 1380, 84, 84), *STEEL),
        x=0,
        y=0,
        z=0,
    )
    parts.append(axle_beam)

    # Single brake drum on left (-X)
    with s3d.facets(12):
        drum = s3d.at(
            s3d.material(s3d.cylinder("brake_drum", 380, 140), *DRUM),
            x=-620,
            y=0,
            z=190,
            ry=90,
        )
        parts.append(drum)

    # Broken leaf spring mounted on top of axle beam
    leaf_main = s3d.at(
        s3d.material(s3d.box("leaf_spring_main", 960, 64, 16), *STEEL),
        x=0,
        y=0,
        z=84,
    )
    leaf_broken = s3d.at(
        s3d.material(s3d.box("leaf_spring_broken", 420, 56, 14), *STEEL),
        x=240,
        y=0,
        z=100,
        ry=-14,
    )
    parts.extend([leaf_main, leaf_broken])

    return s3d.assembly("junkyard_broken_leaf_axle_hub", *parts)
