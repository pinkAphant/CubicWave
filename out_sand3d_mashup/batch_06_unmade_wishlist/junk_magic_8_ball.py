"""Glossy black novelty Magic 8 Ball fortune sphere with white medallion (100x100x100 mm)."""
import sand3d as s3d

BLACK = ("glossy_plastic", "#14161A")
WHITE = ("glossy_plastic", "#F4F4F0")
RING = ("plastic", "#242830")


def build():
    parts = []
    with s3d.facets(12):
        parts.append(s3d.material(s3d.cylinder("orb_pad", 36, 4), *RING))
        parts.append(s3d.material(s3d.sphere("eight_ball", 100), *BLACK))
        parts.append(s3d.at(s3d.material(s3d.cylinder("medallion", 42, 4), *WHITE), y=-48, z=50, rx=90))
    return s3d.assembly("junk_magic_8_ball", *parts)
