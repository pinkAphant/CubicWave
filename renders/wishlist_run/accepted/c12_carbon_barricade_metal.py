"""Rust C12 carbon skin barricade metal seated at z=0: woven carbon fiber (#1e2024) and anodized red (#d92b2b) spiked metal defensive barricade with angled A-frame struts and razor crossbars. Use `s3d.facets(8)` for curved solids and keep all parts grounded cleanly at z=0."""
import sand3d as s3d

CARBON = ("painted_metal", "#1E2024")
RED = ("painted_metal", "#D92B2B")
STEEL = ("steel", "#34383E")


def build():
    parts = []
    for sx in (-1, 1):
        parts.append(s3d.at(s3d.material(s3d.box(f"foot_{sx}", 120, 650, 40), *STEEL), x=sx * 820, z=0))
        parts.append(s3d.at(s3d.material(s3d.box(f"strut_f_{sx}", 70, 70, 1020), *CARBON), x=sx * 820, y=-220, z=40, rx=-18))
        parts.append(s3d.at(s3d.material(s3d.box(f"strut_b_{sx}", 70, 70, 1020), *CARBON), x=sx * 820, y=220, z=40, rx=18))
    parts.append(s3d.at(s3d.material(s3d.box("main_plate", 1800, 60, 620), *CARBON), y=-120, z=220))
    parts.append(s3d.at(s3d.material(s3d.box("top_rail", 1800, 80, 80), *RED), z=840))
    parts.append(s3d.at(s3d.material(s3d.box("cross_bar_1", 1700, 40, 40), *RED), y=-160, z=420, ry=22))
    parts.append(s3d.at(s3d.material(s3d.box("cross_bar_2", 1700, 40, 40), *RED), y=-160, z=420, ry=-22))
    return s3d.assembly("c12_carbon_barricade_metal", *parts)
