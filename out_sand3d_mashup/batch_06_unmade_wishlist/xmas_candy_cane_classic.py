"""Classic peppermint striped candy cane standing on display base (110x40x240 mm)."""
import math
import sand3d as s3d

WHITE = ("glossy_plastic", "#F7F7F5")
RED = ("glossy_plastic", "#D92323")
GOLD = ("brass", "#D6AA3A")


def build():
    parts = []
    with s3d.facets(10):
        parts.append(s3d.material(s3d.cylinder("cane_stand", 76, 14), *GOLD))
        for i in range(6):
            mat = WHITE if i % 2 == 0 else RED
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"cane_shaft_{i}", 26, 26), *mat), x=-22, z=14 + i * 26))
        for j in range(6):
            ang = math.radians(j * 36)
            cx = 22 - 44 * math.cos(ang) * 0.5 - 22 * (1 - math.cos(ang))
            # semi-circular hook centered at x=12, z=170, radius 34
            hx = 12 - 34 * math.cos(ang)
            hz = 170 + 34 * math.sin(ang)
            mat = WHITE if j % 2 == 0 else RED
            parts.append(s3d.at(s3d.material(s3d.sphere(f"cane_hook_{j}", 26), *mat), x=hx, z=hz - 13))
    return s3d.assembly("xmas_candy_cane_classic", *parts)
