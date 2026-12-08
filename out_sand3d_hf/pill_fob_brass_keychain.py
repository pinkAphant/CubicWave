"""Waterproof machined brass keychain pill fob, 24 x 24 x 64 mm."""
import sand3d as s3d

DIAMETER = 24
HEIGHT = 64

BRASS = ("brass", "#D4AA46")
RUBBER = ("rubber", "#222428")


def build():
    parts = []
    with s3d.facets(18):
        body = s3d.at(s3d.material(s3d.cylinder("watertight_pill_fob_body", 24, 40), *BRASS), z=0)
    parts.append(body)
    with s3d.facets(8):
        seal = s3d.at(s3d.material(s3d.cylinder("cap_o_ring_seal", 20, 8), *RUBBER), z=40)
    parts.append(seal)
    with s3d.facets(12):
        cap = s3d.at(s3d.material(s3d.cylinder("knurled_screw_cap", 24, 8), *BRASS), z=48)
    parts.append(cap)
    with s3d.facets(8):
        loop = s3d.at(s3d.material(s3d.tube("top_keyring_loop", 20, 10, 8), *BRASS), z=56)
    parts.append(loop)
    return s3d.assembly("pill_fob_brass_keychain", *parts)
