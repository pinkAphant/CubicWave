"""Vintage thumb-pump brass oil can with curved lever and long spout."""
import sand3d as s3d

BRASS = ("brass", "#C89B3C")
DARK_STEEL = ("steel", "#3A3E44")


def build():
    parts = []
    with s3d.facets(12):
        # Conical brass reservoir seated at z=0
        reservoir = s3d.at(
            s3d.material(s3d.cone("brass_reservoir", 110, 145, d2=64), *BRASS),
            x=-22,
            z=0,
        )
        # Side loop handle on -X
        handle = s3d.at(
            s3d.material(s3d.torus("side_loop_handle", 68, 12), *DARK_STEEL),
            x=-62,
            z=72,
            ry=90,
        )
        # Long tapered spout on +X reaching x=+55
        spout = s3d.at(
            s3d.material(s3d.cone("long_tapered_spout", 26, 118, d2=10), *BRASS),
            x=22,
            z=118,
            ry=68,
        )
        # Curved thumb pump lever on top
        lever = s3d.at(
            s3d.material(s3d.box("thumb_pump_lever", 58, 14, 12), *DARK_STEEL),
            x=-18,
            z=152,
            ry=-18,
        )
        parts.extend([reservoir, handle, spout, lever])
    return s3d.assembly("longdrive_vintage_oil_spout_can", *parts)
