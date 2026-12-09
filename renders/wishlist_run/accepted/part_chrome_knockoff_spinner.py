"""part_chrome_knockoff_spinner — 140x140x60 mm three-ear chrome knockoff wheel spinner seated at z=0.

`chrome` (#cfd6dc) hexagonal center hub with three swept wing ears (`s3d.facets(12)`).
"""
import math
import sand3d as s3d

CHROME = ("chrome", "#cfd6dc")


def build():
    parts = []
    with s3d.facets(12):
        hub = s3d.at(s3d.material(s3d.cylinder("spinner_hub", 60, 60), *CHROME), z=0)
        parts.append(hub)
        for i in range(3):
            a = math.radians(i * 120)
            ear = s3d.at(s3d.material(s3d.cylinder(f"spinner_ear_{i}", 40, 40), *CHROME),
                         x=50 * math.cos(a), y=50 * math.sin(a), z=10)
            parts.append(ear)
    return s3d.assembly("part_chrome_knockoff_spinner", *parts)
