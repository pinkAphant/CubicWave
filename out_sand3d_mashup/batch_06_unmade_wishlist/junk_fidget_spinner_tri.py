"""Three-arm metallic fidget spinner with central bearing cap and counterweights (78x78x14 mm)."""
import math
import sand3d as s3d

BODY = ("aluminium", "#3B7AD9")
CAP = ("chrome", "#E0E6EC")
WEIGHT = ("brass", "#D9AC3C")


def build():
    parts = []
    with s3d.facets(12):
        parts.append(s3d.material(s3d.cylinder("center_hub", 26, 10), *BODY))
        parts.append(s3d.at(s3d.material(s3d.cylinder("bearing_cap", 20, 14), *CAP), z=-2))
    for i in range(3):
        ang = i * (2 * math.pi / 3)
        ax = 24 * math.cos(ang)
        ay = 24 * math.sin(ang)
        parts.append(s3d.at(s3d.chamfer(s3d.material(s3d.box(f"arm_{i}", 34, 22, 10), *BODY), 2), x=ax * 0.6, y=ay * 0.6, z=0, rz=math.degrees(ang)))
        with s3d.facets(10):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"weight_{i}", 24, 10), *WEIGHT), x=ax, y=ay, z=0))
    return s3d.assembly("junk_fidget_spinner_tri", *parts)
