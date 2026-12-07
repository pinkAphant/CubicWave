"""Festive red-and-gold snow globe enclosing a miniature snowman (135x135x155 mm)."""
import sand3d as s3d

RED = ("glossy_plastic", "#B81D24")
GOLD = ("brass", "#E0B43E")
GLASS = ("glass", "#EAF7FC")
SNOW = ("snow", "#F8FAFC")
CARROT = ("plastic", "#EE6A1E")


def build():
    parts = []
    with s3d.facets(12):
        parts.append(s3d.material(s3d.cylinder("base_drum", 116, 38), *RED))
        parts.append(s3d.at(s3d.material(s3d.torus("gold_trim", 114, 10), *GOLD), z=34))
        parts.append(s3d.at(s3d.material(s3d.sphere("globe_glass", 126), *GLASS), z=30))
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.sphere("mini_man_b", 38), *SNOW), z=46))
        parts.append(s3d.at(s3d.material(s3d.sphere("mini_man_h", 26), *SNOW), z=78))
        parts.append(s3d.at(s3d.material(s3d.cone("mini_carrot", 6, 16, 0), *CARROT), y=-14, z=90, rx=90))
    return s3d.assembly("xmas_snow_globe_snowman", *parts)
