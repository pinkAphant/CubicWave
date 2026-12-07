"""Chunky round knit-style floor pouf ottoman (540x540x380 mm)."""
import sand3d as s3d

FABRIC = ("fabric", "#D4C5AE")
BELT = ("fabric", "#C4B39A")


def build():
    parts = []
    with s3d.facets(12):
        body = s3d.material(s3d.cylinder("pouf_body", 516, 380), *FABRIC)
    body = s3d.chamfer(body, 30)
    body = s3d.at(body, z=0)
    parts.append(body)
    # Gently domed top pad (kept narrow so the bbox stays 380 in Z)
    with s3d.facets(12):
        dome = s3d.material(s3d.cylinder("pouf_top_pad", 380, 32), *FABRIC)
    dome = s3d.chamfer(dome, 16)
    dome = s3d.at(dome, z=350)
    parts.append(dome)
    # Three horizontal belt-rib bands reaching the full 540mm diameter
    for i, zb in enumerate((60, 170, 280)):
        prof = s3d.poly([(252, 0), (270, 0), (270, 40), (252, 40)])
        with s3d.facets(12):
            band = s3d.material(s3d.revolve("belt_rib_%d" % i, prof), *BELT)
        band = s3d.at(band, z=zb)
        parts.append(band)
    return s3d.assembly("ottoman_pouf_round", *parts)
