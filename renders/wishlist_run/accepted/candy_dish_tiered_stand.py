"""Two-tier cut-glass bonbon stand with brass center rod and ring handle."""
import sand3d as s3d

GLASS = ("glass", "#E6F4F8")
BRASS = ("brass", "#D6B04A")


def build():
    parts = []
    with s3d.facets(12):
        # Lower 196 mm scalloped plate at z=0
        lower_foot = s3d.at(s3d.cylinder("lower_foot", 110, 12), z=0)
        lower_stem = s3d.at(s3d.cylinder("lower_stem", 24, 96), z=12)
        lower_dish = s3d.at(s3d.cone("lower_dish", 110, 36, d2=196), z=108)
        parts.extend([s3d.material(lower_foot, *BRASS), s3d.material(lower_stem, *BRASS), s3d.material(lower_dish, *GLASS)])

        # Upper 136 mm dish at z=120
        upper_stem = s3d.at(s3d.cylinder("upper_stem", 20, 80), z=120)
        upper_dish = s3d.at(s3d.cone("upper_dish", 76, 28, d2=136), z=200)
        parts.extend([s3d.material(upper_stem, *BRASS), s3d.material(upper_dish, *GLASS)])

        # Brass ring handle on top (z=228..236)
        ring = s3d.at(s3d.torus("ring_handle", 48, 8), z=212)
        parts.append(s3d.material(ring, *BRASS))

    return s3d.assembly("candy_dish_tiered_stand", *parts)
