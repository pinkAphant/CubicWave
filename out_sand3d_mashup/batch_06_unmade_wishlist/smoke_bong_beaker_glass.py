"""Borosilicate beaker-base glass water pipe with angled downstem and bowl (130x130x320 mm)."""
import sand3d as s3d

GLASS = ("glass", "#C8EEFA")
ACCENT = ("glass", "#3A86FF")
WATER = ("water", "#9BE0FA")


def build():
    parts = []
    with s3d.facets(12):
        parts.append(s3d.material(s3d.cone("beaker_base", 128, 120, 48), *GLASS))
        parts.append(s3d.at(s3d.material(s3d.cylinder("beaker_water", 104, 48), *WATER), z=8))
        parts.append(s3d.at(s3d.material(s3d.cylinder("neck_tube", 48, 185), *GLASS), z=120))
        parts.append(s3d.at(s3d.material(s3d.torus("mouth_lip", 54, 10), *ACCENT), z=304))
        parts.append(s3d.at(s3d.material(s3d.cylinder("downstem", 16, 92), *GLASS), x=32, z=68, ry=42))
        parts.append(s3d.at(s3d.material(s3d.cone("herb_bowl", 18, 28, 32), *ACCENT), x=72, z=108, ry=42))
    return s3d.assembly("smoke_bong_beaker_glass", *parts)
