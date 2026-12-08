"""Tripod boom microphone stand with large-diaphragm condenser mic and pop filter."""
import sand3d as s3d

STEEL = ("steel", "#23262C")
BRASS = ("brass", "#D9AC3C")
FABRIC = ("fabric", "#1E2024")
CHROME = ("chrome", "#D0D6DC")


def build():
    parts = []
    with s3d.facets(8):
        # 3-leg tripod base seated at z=0
        for i, (lx, ly) in enumerate(((220, 0), (-110, 190), (-110, -190))):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"tripod_leg_{i}", 24, 260), *STEEL), x=lx, y=ly, z=12, ry=42 if lx > 0 else -42))
        parts.append(s3d.at(s3d.material(s3d.cylinder("stand_hub", 64, 80), *STEEL), z=180))
        parts.append(s3d.at(s3d.material(s3d.cylinder("lower_post", 32, 1080), *STEEL), z=260))
        parts.append(s3d.at(s3d.material(s3d.cylinder("upper_post", 22, 320), *STEEL), z=1200))
        parts.append(s3d.at(s3d.material(s3d.cylinder("boom_clamp", 48, 64), *STEEL), z=1420))
        parts.append(s3d.at(s3d.material(s3d.cylinder("boom_arm", 20, 420), *STEEL), x=-20, y=0, z=1450, ry=90))
        parts.append(s3d.at(s3d.material(s3d.cylinder("shock_mount", 76, 48), *BRASS), x=360, y=0, z=1400))
        parts.append(s3d.at(s3d.material(s3d.cylinder("condenser_mic", 52, 140), *CHROME), x=360, y=0, z=1380))
        parts.append(s3d.at(s3d.material(s3d.cylinder("pop_filter", 120, 12), *FABRIC), x=360, y=-110, z=1400, rx=90))

    return s3d.assembly("hobby_mic_boom_stand_condenser", *parts)
