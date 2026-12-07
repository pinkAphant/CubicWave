"""Glass plasma globe novelty lamp on black pedestal with glowing purple filaments (160x160x240 mm)."""
import math
import sand3d as s3d

BASE = ("plastic", "#1C1E22")
GLASS = ("glass", "#D8D0F0")
CORE = ("light", "#FF4AD8")
ARC = ("light", "#8C52FF")


def build():
    parts = []
    with s3d.facets(12):
        parts.append(s3d.material(s3d.cone("plasma_base", 132, 76, 96), *BASE))
        parts.append(s3d.at(s3d.material(s3d.cylinder("plasma_stem", 14, 72), *BASE), z=76))
        parts.append(s3d.at(s3d.material(s3d.sphere("plasma_electrode", 28), *CORE), z=142))
        parts.append(s3d.at(s3d.material(s3d.sphere("plasma_orb", 160), *GLASS), z=76))
    for i in range(5):
        ang = i * (2 * math.pi / 5)
        parts.append(s3d.at(s3d.material(s3d.box(f"arc_{i}", 4, 4, 64), *ARC), x=24 * math.cos(ang), y=24 * math.sin(ang), z=156, rx=32 * math.sin(ang), ry=32 * math.cos(ang)))
    return s3d.assembly("nightstand_plasma_globe_orb", *parts)
