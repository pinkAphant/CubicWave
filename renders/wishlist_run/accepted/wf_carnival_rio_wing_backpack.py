"""Sambadrome carnival feathered wing-rig on display stand seated at z=0."""
import math
import sand3d as s3d

BRASS = ("brass", "#E2B644")
PINK = ("fabric", "#E0287A")
CYAN = ("fabric", "#00B4D8")
GOLD = ("fabric", "#F5C518")


def build():
    parts = []
    with s3d.facets(12):
        parts.append(s3d.at(s3d.material(s3d.cylinder("display_base", 340, 44), *BRASS), z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("display_post", 48, 1060), *BRASS), z=44))
        parts.append(s3d.at(s3d.material(s3d.cylinder("harness_ring", 220, 36), *BRASS), z=1100))
    # 18 sweeping plume arches radiating outward from harness ring
    for i in range(18):
        deg = i * 20
        rad = math.radians(deg)
        mat = [PINK, CYAN, GOLD][i % 3]
        # Plume arch: rises from harness ring (z=1120) to z=1450
        parts.append(s3d.at(s3d.material(s3d.box(f"plume_{i}", 24, 24, 340), *mat), x=math.cos(rad) * 520, y=math.sin(rad) * 120, z=1110, ry=28 * math.cos(rad), rz=deg))
    return s3d.assembly("wf_carnival_rio_wing_backpack", *parts)
