"""flameless_led_pillar_trio — 215x110x158 mm trio of ivory flameless LED pillar candles.

Three `plastic` (#F2ECE0) ivory pillars (66 mm dia, heights 120/158/136 mm) with scalloped
wax rims and warm `light` (#FFAA44) teardrop plastic flames, seated flush at z=0.
"""
import sand3d as s3d

W, D, H = 215, 110, 158
IVORY = ("plastic", "#F2ECE0")
FLAME = ("light", "#FFAA44")

# (x, y, body height, flame height)
PILLARS = ((-72, 0, 120, 22), (0, 18, 158, 22), (72, -12, 136, 22))


def build():
    parts = []
    with s3d.facets(6):
        for i, (x, y, h, fh) in enumerate(PILLARS):
            body = s3d.at(s3d.material(s3d.cylinder(f"pillar_{i}", 66, h), *IVORY),
                         x=x, y=y, z=0)
            parts.append(body)
            flame = s3d.at(s3d.material(s3d.cone(f"flame_{i}", 24, fh), *FLAME),
                           x=x, y=y, z=h)
            parts.append(flame)
    return s3d.assembly("flameless_led_pillar_trio", *parts)
