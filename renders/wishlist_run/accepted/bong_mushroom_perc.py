"""Psychedelic glass water pipe with spotted mushroom percolator dome and wavy neck."""
import sand3d as s3d

GLASS = ("glass", "#d8eef4")
RED = ("painted_metal", "#e84458")
WHITE = ("painted_metal", "#f4f4f0")


def build():
    parts = []
    with s3d.facets(12):
        # Hollowed glass bulb base seated at z=0
        bulb_outer = s3d.at(s3d.sphere("glass_bulb_outer", 144), z=0)
        bulb_cut = s3d.at(s3d.sphere("glass_bulb_cut", 124), z=12)
        parts.append(s3d.material(s3d.cut(bulb_outer, bulb_cut), *GLASS))

        # Internal spotted mushroom percolator dome
        with s3d.facets(8):
            stem = s3d.at(s3d.cylinder("mushroom_stem", 24, 48), z=12)
            cap = s3d.at(s3d.dome("mushroom_cap", 76, 36), z=60)
            parts.append(s3d.material(stem, *WHITE))
            parts.append(s3d.material(cap, *RED))

        # Wavy neck tube rising to z=340
        with s3d.facets(8):
            neck = s3d.at(s3d.tube("wavy_neck", 44, 28, 220), z=120)
            mouth = s3d.at(s3d.cone("flared_mouth", 44, 44, d2=72), z=296)
            parts.append(s3d.material(neck, *GLASS))
            parts.append(s3d.material(mouth, *GLASS))

    return s3d.assembly("bong_mushroom_perc", *parts)
