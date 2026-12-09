"""Nested 3-piece garage funnel set seated at z=0 (180x180x220 mm)."""
import sand3d as s3d

ORANGE = ("plastic", "#D85824")
YELLOW = ("plastic", "#E4B424")
BLACK = ("plastic", "#242628")


def _funnel(name, mat, d_bot, d_top, h, tab_w, tab_h):
    with s3d.facets(12):
        body = s3d.at(s3d.material(s3d.cone(name + "_cone", d_bot, h, d2=d_top), *mat), z=0)
    tab = s3d.at(s3d.material(s3d.box(name + "_tab", tab_w, 10, tab_h), *mat), z=h - tab_h)
    return s3d.group(name, body, tab)


def build():
    large = _funnel("funnel_large", ORANGE, 36, 180, 120, 24, 40)
    large = s3d.at(large, x=-45, y=-45)
    med = _funnel("funnel_medium", YELLOW, 28, 120, 100, 20, 34)
    med = s3d.at(med, x=20, y=20)
    small = _funnel("funnel_small", BLACK, 20, 80, 80, 16, 28)
    small = s3d.at(small, x=40, y=40)
    return s3d.assembly("longdrive_funnel_nested_set", large, med, small)
