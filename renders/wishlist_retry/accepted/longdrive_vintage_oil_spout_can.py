"""Vintage thumb-pump brass oil can with curved lever and long tapered spout."""
import sand3d as s3d

BRASS = ("brass", "#C89B3C")
DARK_STEEL = ("steel", "#3A3E44")


def build():
    with s3d.facets(12):
        base_ring = s3d.at(s3d.material(s3d.cylinder("can_base_ring", 110, 14), *BRASS), z=0)
        reservoir = s3d.at(s3d.material(s3d.cone("conical_reservoir", 108, 126, d2=46), *BRASS), z=14)
        neck = s3d.at(s3d.material(s3d.cylinder("pump_neck", 38, 28), *BRASS), z=140)
        pump_cap = s3d.at(s3d.material(s3d.cone("pump_cap", 42, 22, d2=24), *BRASS), z=168)
        thumb_lever = s3d.at(s3d.material(s3d.box("thumb_lever", 14, 72, 10), *DARK_STEEL), y=-24, z=186)
        spout = s3d.at(s3d.material(s3d.cone("tapered_spout", 24, 110, d2=10), *BRASS), x=22, y=0, z=142, ry=68)

    handle = s3d.wire("side_loop_handle", [(42, 0, 100), (82, 0, 108), (82, 0, 42), (42, 0, 34)], 12)
    handle = s3d.material(handle, *BRASS)

    return s3d.assembly(
        "longdrive_vintage_oil_spout_can",
        base_ring, reservoir, neck, pump_cap, thumb_lever, spout, handle,
    )
