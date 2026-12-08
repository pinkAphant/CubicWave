"""Vintage countertop glass globe peanut/pretzel dispenser seated at z=0 on painted_metal (#c43228) cast base with pull chute."""
import sand3d as s3d

RED = ("painted_metal", "#C43228")
GLASS = ("glass", "#D8EEF4")
BRASS = ("brass", "#D6A84C")
CHUTE = ("plastic", "#2A2E34")


def build():
    parts = []
    with s3d.facets(12):
        parts.append(s3d.at(s3d.material(s3d.cylinder("dispenser_base", 220, 48), *RED), z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("base_collar", 180, 24), *BRASS), z=48))
        parts.append(s3d.at(s3d.material(s3d.sphere("glass_globe", 220), *GLASS), z=72))
        parts.append(s3d.at(s3d.material(s3d.cylinder("globe_cap", 120, 28), *BRASS), z=272))
        parts.append(s3d.at(s3d.material(s3d.sphere("cap_finial", 44), *BRASS), z=300))
    parts.append(s3d.at(s3d.material(s3d.box("pull_chute", 64, 48, 48), *CHUTE), y=-104, z=12))
    return s3d.assembly("bar_pretzel_dispenser", *parts)
