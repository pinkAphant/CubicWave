"""Psychedelic glass water pipe with internal spotted mushroom percolator dome and wavy neck."""
import sand3d as s3d

GLASS = ("glass", "#d8eef4")
RED = ("painted_metal", "#e84458")
WHITE = ("painted_metal", "#f4f4f0")


def build():
    parts = []
    with s3d.facets(12):
        # Hollow glass bulb base seated at z=0
        bulb_outer = s3d.at(s3d.sphere("glass_bulb", 144), z=0)
        bulb_cut = s3d.at(s3d.sphere("bulb_cavity", 124), z=12)
        parts.append(s3d.material(s3d.cut(bulb_outer, bulb_cut), *GLASS))

        # Internal spotted mushroom percolator dome
        with s3d.facets(8):
            stem = s3d.at(s3d.cylinder("perco_stem", 24, 56), z=12)
            cap = s3d.at(s3d.dome("perco_cap", 84, 42), z=68)
            parts.append(s3d.material(stem, *WHITE))
            parts.append(s3d.material(cap, *RED))

        # Wavy neck tube + flared mouthpiece
        with s3d.facets(8):
            neck = s3d.at(s3d.tube("wavy_neck", 44, 28, 180), z=110)
            mouth = s3d.at(s3d.cone("mouthpiece", 44, 50, d2=72), z=290)
            parts.append(s3d.material(neck, *GLASS))
            parts.append(s3d.material(mouth, *GLASS))

    return s3d.assembly("bong_mushroom_perc", *parts)
