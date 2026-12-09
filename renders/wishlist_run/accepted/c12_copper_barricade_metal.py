"""Rust C12 copper skin barricade metal seated at z=0: oxidized copper (#3a8e7e) and hammered bronze (#b87333) spiked metal defensive barricade with angled A-frame struts and razor crossbars. Use `s3d.facets(8)` for curved solids and keep all parts grounded cleanly at z=0."""
import sand3d as s3d

COPPER = ("copper", "#3A8E7E")
BRONZE = ("copper", "#B87333")
STEEL = ("brushed_steel", "#7A8288")


def build():
    parts = []
    for sx in (-1, 1):
        parts.append(s3d.at(s3d.material(s3d.box(f"foot_{sx}", 120, 650, 60), *STEEL), x=sx * 780, z=0))
        parts.append(s3d.at(s3d.material(s3d.box(f"strut_f_{sx}", 70, 70, 1100), *BRONZE), x=sx * 780, y=-220, z=60, rx=-18))
        parts.append(s3d.at(s3d.material(s3d.box(f"strut_b_{sx}", 70, 70, 1100), *BRONZE), x=sx * 780, y=220, z=60, rx=18))
    parts.append(s3d.at(s3d.material(s3d.box("copper_plate", 1800, 60, 760), *COPPER), y=-120, z=220))
    parts.append(s3d.at(s3d.material(s3d.box("top_rail", 1800, 80, 80), *BRONZE), z=980))
    for i, sx in enumerate((-1, 0, 1)):
        parts.append(s3d.at(s3d.material(s3d.wedge(f"razor_{i}", 180, 180, 220, top=20), *STEEL), x=sx * 600, y=-120, z=1060))
    return s3d.assembly("c12_copper_barricade_metal", *parts)
