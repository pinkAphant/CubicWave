"""Knurled anodized four-piece herb grinder with clear top window (64x64x50 mm)."""
import sand3d as s3d

ALU = ("aluminium", "#2E3440")
RING = ("brass", "#D9AC3C")
GLASS = ("glass", "#E6F4FA")


def build():
    parts = []
    with s3d.facets(12):
        parts.append(s3d.material(s3d.cylinder("pollen_catch", 62, 14), *ALU))
        parts.append(s3d.at(s3d.material(s3d.cylinder("center_ring", 64, 16), *RING), z=14))
        parts.append(s3d.at(s3d.material(s3d.cylinder("grind_chamber", 62, 12), *ALU), z=30))
        parts.append(s3d.at(s3d.material(s3d.cylinder("grinder_lid", 64, 8), *ALU), z=42))
        parts.append(s3d.at(s3d.material(s3d.cylinder("top_window", 46, 3), *GLASS), z=48))
    return s3d.assembly("smoke_herb_grinder_4pc", *parts)
