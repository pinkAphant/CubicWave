"""Ergonomic electric callus remover wand with rotating mineral roller head."""
import sand3d as s3d

PLASTIC = ("plastic", "#E8ECEF")
RUBBER = ("rubber", "#4AC4C8")
ROCK = ("rock", "#7A7E84")


def build():
    parts = []
    with s3d.facets(8):
        # Contoured ergonomic handle seated flush at z=0
        handle = s3d.at(
            s3d.material(s3d.cylinder("contoured_handle", 34, 128), *PLASTIC),
            x=-8,
            z=0,
        )
        parts.append(handle)

        # Rubber grip insert on front of handle
        grip = s3d.at(
            s3d.material(s3d.box("rubber_grip_insert", 12, 26, 72), *RUBBER),
            x=8,
            z=32,
        )
        parts.append(grip)

        # Angled neck connecting handle to roller head
        neck = s3d.at(
            s3d.material(s3d.box("roller_neck", 22, 22, 24), *PLASTIC),
            x=-8,
            z=124,
        )
        parts.append(neck)

        # Rotating mineral roller head (cylinder along Y)
        roller = s3d.at(
            s3d.material(s3d.cylinder("mineral_roller_head", 28, 44), *ROCK),
            x=-8,
            y=22,
            z=154,
            rx=90,
        )
        parts.append(roller)

    return s3d.assembly("callus_grinder_wand", *parts)
