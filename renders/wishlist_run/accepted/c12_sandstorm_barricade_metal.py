"""Rust C12 sandstorm skin barricade metal seated at z=0: desert tan (#c8b08a) and matte olive (#555d42) spiked metal defensive barricade with angled A-frame struts and razor crossbars. Use `s3d.facets(8)` for curved solids and keep all parts grounded cleanly at z=0."""
import sand3d as s3d

TAN = ("painted_metal", "#C8B08A")
OLIVE = ("painted_metal", "#555D42")
STEEL = ("brushed_steel", "#7A8088")


def build():
    parts = []
    for sx in (-1, 1):
        parts.append(s3d.at(s3d.material(s3d.box(f"foot_{sx}", 120, 650, 60), *STEEL), x=sx * 780, z=0))
        parts.append(s3d.at(s3d.material(s3d.box(f"strut_f_{sx}", 70, 70, 1100), *TAN), x=sx * 780, y=-220, z=60, rx=-12))
        parts.append(s3d.at(s3d.material(s3d.box(f"strut_b_{sx}", 70, 70, 1100), *TAN), x=sx * 780, y=220, z=60, rx=12))
    parts.append(s3d.at(s3d.material(s3d.box("shield_plate", 1800, 60, 900), *OLIVE), z=120))
    parts.append(s3d.at(s3d.material(s3d.box("top_rail", 1800, 80, 80), *TAN), z=1020))
    for i, sx in enumerate((-1, 1)):
        parts.append(s3d.at(s3d.material(s3d.box(f"razor_bar_{i}", 1700, 40, 40), *STEEL), z=570, ry=25 if i == 0 else -25))
    for i, sx in enumerate((-1, 1)):
        parts.append(s3d.at(s3d.material(s3d.box(f"spike_{i}", 60, 60, 260), *STEEL), x=sx * 600, y=-60, z=1020))
    return s3d.assembly("c12_sandstorm_barricade_metal", *parts)
