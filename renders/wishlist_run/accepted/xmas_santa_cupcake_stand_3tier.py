"""3-tier holiday cupcake tower with frosted cupcakes seated at z=0."""
import sand3d as s3d

BRASS = ("brass", "#d4a843")
RED = ("ceramic", "#c92a2a")
SNOW = ("snow", "#faf7f2")


def build():
    parts = []
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("tower_foot", 140, 18), *BRASS), z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("spindle", 24, 322), *BRASS), z=18))
        for i, (d, z) in enumerate(((310, 40), (220, 150), (140, 260))):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"plate_{i}", d, 16), *RED), z=z))
            for j in range(3):
                import math
                a = j * 2 * math.pi / 3 + i * 0.5
                x = int((d / 2 - 30) * math.cos(a))
                y = int((d / 2 - 30) * math.sin(a))
                parts.append(s3d.at(s3d.material(s3d.cylinder(f"cupcake_{i}_{j}", 48, 40), *SNOW), x=x, y=y, z=z + 16))
    return s3d.assembly("xmas_santa_cupcake_stand_3tier", *parts)
