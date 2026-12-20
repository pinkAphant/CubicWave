"""Ornate lion-head brass festival door knocker with hinged ring striker."""
import sand3d as s3d

BRASS = ("brass", "#D6A84A")


def build():
    parts = []
    # Cast brass medallion backplate seated at z=0
    plate = s3d.at(s3d.material(s3d.box("knocker_medallion_plate", 150, 24, 220), *BRASS), y=20, z=0)
    parts.append(plate)

    # Stylized lion-head boss & mane relief
    mane = s3d.at(s3d.material(s3d.box("lion_mane_relief", 110, 20, 110), *BRASS), y=2, z=100)
    snout = s3d.at(s3d.material(s3d.box("lion_snout_boss", 44, 24, 48), *BRASS), y=-10, z=126)
    parts.extend([mane, snout])

    # Hinged ring striker suspended below the snout
    with s3d.facets(12):
        ring = s3d.at(s3d.material(s3d.torus("striker_ring", 110, 16), *BRASS), y=-12, z=0)
        parts.append(ring)

    return s3d.assembly("wf_holi_brass_door_knocker", *parts)
