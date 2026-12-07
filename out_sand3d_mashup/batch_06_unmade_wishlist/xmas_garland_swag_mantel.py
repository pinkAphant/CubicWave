"""Arched mantel pine swag garland with glowing warm bulbs and red bows (580x120x160 mm)."""
import sand3d as s3d

PINE = ("leaf", "#1C5A2B")
RED = ("velvet", "#B81D24")
WARM = ("light", "#FFE066")


def build():
    parts = []
    with s3d.facets(10):
        for i in range(9):
            gx = -240 + i * 60
            gz = 55 * (1 - (gx / 240.0) ** 2)
            parts.append(s3d.at(s3d.material(s3d.sphere(f"pine_tuft_{i}", 76), *PINE), x=gx, z=gz))
            if i % 2 == 1:
                parts.append(s3d.at(s3d.material(s3d.sphere(f"bulb_{i}", 20), *WARM), x=gx, y=-34, z=gz + 18))
        for bx in (-170, 170):
            parts.append(s3d.at(s3d.material(s3d.sphere(f"swag_bow_{bx}", 28), *RED), x=bx, y=-36, z=68))
    return s3d.assembly("xmas_garland_swag_mantel", *parts)
