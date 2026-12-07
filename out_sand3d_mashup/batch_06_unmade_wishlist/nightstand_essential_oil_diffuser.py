"""Ribbed ceramic ultrasonic essential oil diffuser with warm glow ring (130x130x165 mm)."""
import sand3d as s3d

CERAMIC = ("ceramic", "#F4EFE6")
GLOW = ("light", "#FFE180")
WOOD = ("oak", "#9C6B3B")


def build():
    parts = []
    with s3d.facets(12):
        parts.append(s3d.material(s3d.cylinder("diff_base", 126, 26), *WOOD))
        parts.append(s3d.at(s3d.material(s3d.torus("diff_glow_ring", 126, 6), *GLOW), z=24))
        parts.append(s3d.at(s3d.material(s3d.cone("diff_dome", 128, 118, 42), *CERAMIC), z=26))
        parts.append(s3d.at(s3d.material(s3d.cylinder("mist_chimney", 36, 22), *CERAMIC), z=142))
    return s3d.assembly("nightstand_essential_oil_diffuser", *parts)
