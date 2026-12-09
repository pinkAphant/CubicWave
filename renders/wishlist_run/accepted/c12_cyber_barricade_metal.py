"""Rust C12 cyber skin barricade metal seated at z=0: electric violet (#7b2cbf) and chrome (#cfd4da) spiked metal defensive barricade with angled A-frame struts and razor crossbars. Use `s3d.facets(8)` for curved solids and keep all parts grounded cleanly at z=0."""
import sand3d as s3d

VIOLET = ("painted_metal", "#7B2CBF")
CHROME = ("chrome", "#CFD4DA")
STEEL = ("steel", "#23282D")


def build():
    parts = []
    for sx in (-1, 1):
        parts.append(s3d.at(s3d.material(s3d.box(f"foot_{sx}", 120, 650, 40), *STEEL), x=sx * 820, z=0))
        parts.append(s3d.at(s3d.material(s3d.box(f"strut_f_{sx}", 70, 70, 1100), *VIOLET), x=sx * 820, y=-220, z=40, rx=-18))
        parts.append(s3d.at(s3d.material(s3d.box(f"strut_b_{sx}", 70, 70, 1100), *VIOLET), x=sx * 820, y=220, z=40, rx=18))
    parts.append(s3d.at(s3d.material(s3d.box("main_plate", 1800, 60, 760), *VIOLET), z=220))
    parts.append(s3d.at(s3d.material(s3d.box("chrome_band", 1800, 76, 120), *CHROME), z=560))
    for i, sx in enumerate((-1, 0, 1)):
        parts.append(s3d.at(s3d.material(s3d.wedge(f"razor_{i}", 220, 120, 220, top=20), *CHROME), x=sx * 600, y=-40, z=980))
    return s3d.assembly("c12_cyber_barricade_metal", *parts)
