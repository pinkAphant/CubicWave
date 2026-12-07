"""Curved S-bend Sherlock glass pipe with flat standing foot (130x46x96 mm)."""
import sand3d as s3d

GLASS = ("glass", "#3A86FF")
ACCENT = ("glass", "#FFD166")


def build():
    parts = []
    with s3d.facets(10):
        parts.append(s3d.at(s3d.material(s3d.cylinder("sherlock_foot", 38, 10), *ACCENT), x=-38, z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("sherlock_bowl", 42, 62), *GLASS), x=-38, z=10))
        parts.append(s3d.at(s3d.material(s3d.cylinder("neck_curve_1", 18, 48), *GLASS), x=-22, z=28, ry=55))
        parts.append(s3d.at(s3d.material(s3d.cylinder("neck_curve_2", 16, 64), *GLASS), x=16, z=48, ry=32))
    return s3d.assembly("smoke_hand_pipe_sherlock", *parts)
