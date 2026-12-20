"""Eleven-pennant pastel bunting banner with a real suspended cord."""
import sand3d as s3d

WIDTH = 1400
CORD = ("fabric", "#faf7f2")
COLORS = ("#ec4899", "#38bdf8", "#facc15", "#4ade80")


def build():
    parts = []
    with s3d.facets(8):
        for i in range(10):
            x = -630 + i * 140
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"cord_link_{i}", 10, 140), *CORD), x=x, y=0, z=215, ry=90))
        for i in range(11):
            x = -630 + i * 126
            z = 216 if i % 2 == 0 else 208
            parts.append(s3d.at(s3d.material(s3d.box(f"pennant_{i}", 96, 10, 100), "velvet", COLORS[i % 4]), x=x, y=0, z=z))
    return s3d.assembly("party_bunting_banner_rack", *parts)
