"""Glazed pink-frosted donut-shaped ceramic novelty mug with sprinkles (125x90x120 mm)."""
import sand3d as s3d

DOUGH = ("ceramic", "#D9A46A")
ICING = ("ceramic", "#F279A6")
SPRINKLE = ("glossy_plastic", "#42D4F4")


def build():
    parts = []
    with s3d.facets(12):
        parts.append(s3d.at(s3d.material(s3d.torus("donut_body", 112, 42), *DOUGH), z=77, rx=90))
        parts.append(s3d.at(s3d.material(s3d.torus("donut_icing", 114, 34), *ICING), z=84, rx=90))
        parts.append(s3d.at(s3d.material(s3d.torus("donut_handle", 48, 12), *DOUGH), x=56, z=68, rx=90))
    for i, (sx, sz) in enumerate(((-22, 112), (0, 118), (22, 110), (-14, 98))):
        parts.append(s3d.at(s3d.material(s3d.box(f"sprinkle_{i}", 10, 6, 4), *SPRINKLE), x=sx, y=-20, z=sz, ry=i * 35))
    return s3d.assembly("nightstand_novelty_mug_donut", *parts)
