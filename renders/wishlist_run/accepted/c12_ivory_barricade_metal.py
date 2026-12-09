"""Rust C12 ivory skin barricade metal seated at z=0: aged ivory (#e8e0cf) and walnut (#4e3222) spiked metal defensive barricade with angled A-frame struts and razor crossbars. Use `s3d.facets(8)` for curved solids and keep all parts grounded cleanly at z=0."""
import sand3d as s3d

IVORY = ("painted_metal", "#E8E0CF")
WALNUT = ("walnut", "#4E3222")
STEEL = ("steel", "#34383E")


def build():
    parts = []
    for sx in (-1, 1):
        parts.append(s3d.at(s3d.material(s3d.box(f"foot_{sx}", 120, 650, 60), *STEEL), x=sx * 780, z=0))
        parts.append(s3d.at(s3d.material(s3d.box(f"strut_f_{sx}", 70, 70, 1100), *WALNUT), x=sx * 780, y=-220, z=60, rx=-18))
        parts.append(s3d.at(s3d.material(s3d.box(f"strut_b_{sx}", 70, 70, 1100), *WALNUT), x=sx * 780, y=220, z=60, rx=18))
    parts.append(s3d.at(s3d.material(s3d.box("crossbar_1", 1800, 60, 60), *IVORY), y=-120, z=420))
    parts.append(s3d.at(s3d.material(s3d.box("crossbar_2", 1800, 60, 60), *IVORY), y=120, z=760))
    parts.append(s3d.at(s3d.material(s3d.box("top_rail", 1800, 80, 80), *WALNUT), z=1080))
    for i, sx in enumerate((-1, 0, 1)):
        parts.append(s3d.at(s3d.material(s3d.box(f"spike_{i}", 40, 40, 260), *STEEL), x=sx * 600, y=-120, z=1160))
    return s3d.assembly("c12_ivory_barricade_metal", *parts)
