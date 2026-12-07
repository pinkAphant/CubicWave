"""Traditional 9-branch brass Hanukkah menorah with shamash and lit candles (320x90x280 mm)."""
import sand3d as s3d

BRASS = ("brass", "#DFAF3B")
BLUE = ("glossy_plastic", "#2A68C8")
WHITE = ("snow", "#F6F6F2")
FLAME = ("light", "#FFAA2B")


def build():
    parts = []
    with s3d.facets(10):
        parts.append(s3d.material(s3d.cylinder("menorah_base", 110, 24), *BRASS))
        parts.append(s3d.at(s3d.material(s3d.cylinder("menorah_stem", 22, 165), *BRASS), z=24))
    parts.append(s3d.at(s3d.chamfer(s3d.material(s3d.box("crossbar", 310, 18, 16), *BRASS), 3), z=155))
    with s3d.facets(8):
        xs = [-140, -105, -70, -35, 0, 35, 70, 105, 140]
        for i, cx in enumerate(xs):
            is_shamash = (i == 4)
            cz = 185 if is_shamash else 171
            ch = 68 if is_shamash else 58
            cmat = WHITE if is_shamash else BLUE
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"cup_{i}", 22, 14), *BRASS), x=cx, z=cz - 10))
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"candle_{i}", 12, ch), *cmat), x=cx, z=cz))
            parts.append(s3d.at(s3d.material(s3d.cone(f"flame_{i}", 10, 18, 0), *FLAME), x=cx, z=cz + ch))
    return s3d.assembly("holiday_menorah_brass_9branch", *parts)
