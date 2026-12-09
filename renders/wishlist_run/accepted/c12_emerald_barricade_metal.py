"""Rust C12 emerald skin barricade metal seated at z=0: deep emerald (#146b3a) and polished brass (#d4a843) spiked metal defensive barricade with angled A-frame struts and razor crossbars. Use `s3d.facets(8)` for curved solids and keep all parts grounded cleanly at z=0."""
import sand3d as s3d

EMERALD = ("painted_metal", "#146B3A")
BRASS = ("brass", "#D4A843")
STEEL = ("steel", "#343A40")


def build():
    parts = []
    for sx in (-1, 1):
        parts.append(s3d.at(s3d.material(s3d.box(f"foot_{sx}", 120, 650, 40), *STEEL), x=sx * 780, z=0))
        parts.append(s3d.at(s3d.material(s3d.box(f"strut_f_{sx}", 70, 70, 1100), *EMERALD), x=sx * 780, y=-220, z=40, rx=-18))
        parts.append(s3d.at(s3d.material(s3d.box(f"strut_b_{sx}", 70, 70, 1100), *EMERALD), x=sx * 780, y=220, z=40, rx=18))
    parts.append(s3d.at(s3d.material(s3d.box("crossbar_1", 1800, 60, 120), *EMERALD), y=-120, z=420))
    parts.append(s3d.at(s3d.material(s3d.box("crossbar_2", 1800, 60, 120), *EMERALD), y=120, z=760))
    parts.append(s3d.at(s3d.material(s3d.box("top_rail", 1800, 80, 80), *BRASS), z=1080))
    for sx in (-1, 1):
        parts.append(s3d.at(s3d.material(s3d.box(f"end_post_{sx}", 80, 80, 1160), *BRASS), x=sx * 860, z=0))
    return s3d.assembly("c12_emerald_barricade_metal", *parts)
