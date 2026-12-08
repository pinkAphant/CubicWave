"""Emerald Cave Crystal Cluster 780x720x1120 mm seated at z=0: damp mossy cavern rock
hosting seven angled emerald-green hexagonal prism crystals."""
import sand3d as s3d

ROCK = ("rock", "#446e36")
EMERALD = ("glass", "#28b858")


def build():
    parts = []
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("cavern_mound", 780, 220), *ROCK), z=0))
        parts.append(s3d.at(s3d.material(s3d.cone("cavern_peak", 560, 320, d2=220), *ROCK), z=200))
    # seven angled emerald prisms: tall central spire + six satellites
    with s3d.facets(6):
        parts.append(s3d.at(s3d.material(s3d.cylinder("emerald_spire", 150, 640), *EMERALD), z=480))
        parts.append(s3d.at(s3d.material(s3d.cone("emerald_spire_tip", 150, 120, d2=0), *EMERALD), z=1120 - 120))
        for i in range(6):
            import math
            a = math.radians(i * 60)
            x = int(round(230 * math.cos(a)))
            y = int(round(210 * math.sin(a)))
            h = 320 + (i % 3) * 90
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"emerald_prism_{i}", 110, h), *EMERALD), x=x, y=y, z=180, rx=8 if i % 2 else -8, ry=-8 if i % 2 else 8))
    return s3d.assembly("crystal_node_emerald_cluster", *parts)
