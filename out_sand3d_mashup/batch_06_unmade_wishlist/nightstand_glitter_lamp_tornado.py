"""Chrome and glass liquid glitter tornado motion lamp with glowing LED base (110x110x380 mm)."""
import math
import sand3d as s3d

CHROME = ("chrome", "#D8DEE6")
GLASS = ("glass", "#E6F4FA")
LED = ("light", "#48D1FF")
GLITTER = ("brass", "#F5D042")


def build():
    parts = []
    with s3d.facets(12):
        parts.append(s3d.material(s3d.cone("glitter_base", 108, 72, 76), *CHROME))
        parts.append(s3d.at(s3d.material(s3d.cylinder("led_collar", 74, 12), *LED), z=72))
        parts.append(s3d.at(s3d.material(s3d.cone("glass_tube", 72, 240, 48), *GLASS), z=84))
        parts.append(s3d.at(s3d.material(s3d.cone("chrome_cap", 50, 52, 34), *CHROME), z=324))
    with s3d.facets(8):
        for i in range(8):
            ang = i * 0.9
            r = 10 + (i % 3) * 6
            parts.append(s3d.at(s3d.material(s3d.sphere(f"flake_{i}", 10), *GLITTER), x=r * math.cos(ang), y=r * math.sin(ang), z=105 + i * 24))
    return s3d.assembly("nightstand_glitter_lamp_tornado", *parts)
