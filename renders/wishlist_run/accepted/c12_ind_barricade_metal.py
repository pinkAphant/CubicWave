"""Rust C12 industrial skin barricade metal seated at z=0: safety orange (#f06418) and dark slate (#2f353b) spiked metal defensive barricade with angled A-frame struts and razor crossbars. Use `s3d.facets(8)` for curved solids and keep all parts grounded cleanly at z=0."""
import sand3d as s3d

ORANGE = ("painted_metal", "#F06418")
SLATE = ("steel", "#2F353B")
STEEL = ("brushed_steel", "#7A828A")


def build():
    parts = []
    for sx in (-1, 1):
        parts.append(s3d.at(s3d.material(s3d.box(f"foot_{sx}", 120, 650, 40), *SLATE), x=sx * 780, z=0))
        parts.append(s3d.at(s3d.material(s3d.box(f"strut_f_{sx}", 70, 70, 1100), *ORANGE), x=sx * 780, y=-220, z=40, rx=-12))
        parts.append(s3d.at(s3d.material(s3d.box(f"strut_b_{sx}", 70, 70, 1100), *ORANGE), x=sx * 780, y=220, z=40, rx=12))
    parts.append(s3d.at(s3d.material(s3d.box("main_plate", 1800, 60, 520), *ORANGE), z=320))
    parts.append(s3d.at(s3d.material(s3d.box("top_rail", 1800, 80, 80), *SLATE), z=840))
    parts.append(s3d.at(s3d.material(s3d.box("cross_bar_1", 1800, 40, 40), *STEEL), y=-40, z=560, ry=20))
    parts.append(s3d.at(s3d.material(s3d.box("cross_bar_2", 1800, 40, 40), *STEEL), y=-40, z=560, ry=-20))
    return s3d.assembly("c12_ind_barricade_metal", *parts)
