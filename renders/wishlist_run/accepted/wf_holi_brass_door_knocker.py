"""Ornate lion-head brass festival door knocker with hinged ring striker."""
import sand3d as s3d

BRASS = ("brass", "#D6A84A")
DARK_BRASS = ("brass", "#9C732B")


def build():
    parts = []
    # Cast brass medallion backplate seated at z=0 (220 x 24 x 260)
    plate = s3d.at(
        s3d.material(s3d.box("knocker_medallion_plate", 220, 24, 260), *BRASS),
        y=12,
        z=0,
    )
    parts.append(plate)

    # Lion-head boss relief on front (-Y)
    with s3d.facets(8):
        snout = s3d.at(
            s3d.material(s3d.cylinder("lion_snout_boss", 76, 36), *DARK_BRASS),
            x=0,
            y=-2,
            z=110,
            rx=90,
        )
        mane = s3d.at(
            s3d.material(s3d.cylinder("lion_mane_ring", 136, 20), *BRASS),
            x=0,
            y=-2,
            z=148,
            rx=90,
        )
        parts.extend([snout, mane])

    # Hinged ring striker hanging below snout (y in [-56, -12], z in [0, 140])
    with s3d.facets(8):
        ring = s3d.at(
            s3d.material(s3d.torus("striker_brass_ring", 110, 18), *BRASS),
            x=0,
            y=-24,
            z=18,
            rx=90,
        )
        parts.append(ring)

    hinge = s3d.at(
        s3d.material(s3d.box("striker_hinge_bar", 44, 24, 48), *DARK_BRASS),
        x=0,
        y=-24,
        z=112,
    )
    parts.append(hinge)

    return s3d.assembly("wf_holi_brass_door_knocker", *parts)
