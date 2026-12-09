"""Rust C12 rustbelt skin barricade metal seated at z=0: flaking oxide (#8b3a2b) and galvanized steel (#9aa2a8) spiked metal defensive barricade with angled A-frame struts and razor crossbars. Use `s3d.facets(8)` for curved solids and keep all parts grounded cleanly at z=0."""
import sand3d as s3d

OXIDE = ("steel", "#8B3A2B")
GALV = ("brushed_steel", "#9AA2A8")
DARK = ("steel", "#3A3E42")


def build():
    parts = []
    # Two A-frame galvanized steel strut pairs
    for sx in (-780, 780):
        parts.append(s3d.at(s3d.material(s3d.box(f"strut_f_{sx}", 44, 44, 1120), *GALV), x=sx, y=-260, z=0, rx=-22))
        parts.append(s3d.at(s3d.material(s3d.box(f"strut_b_{sx}", 44, 44, 1120), *GALV), x=sx, y=260, z=0, rx=22))
        parts.append(s3d.at(s3d.material(s3d.box(f"foot_f_{sx}", 120, 120, 24), *DARK), x=sx, y=-320, z=0))
        parts.append(s3d.at(s3d.material(s3d.box(f"foot_b_{sx}", 120, 120, 24), *DARK), x=sx, y=320, z=0))
    # Horizontal oxide steel crossbars
    for bz in (280, 620, 920):
        parts.append(s3d.at(s3d.material(s3d.box(f"crossbar_{bz}", 1800, 36, 120), *OXIDE), y=-120, z=bz))
    # Razor wire crossbars projecting forward
    for bz in (420, 780):
        parts.append(s3d.at(s3d.material(s3d.box(f"razor_bar_{bz}", 1760, 28, 28), *GALV), y=-220, z=bz))
    # Angled spear tips on top
    for sx in (-600, -200, 200, 600):
        parts.append(s3d.at(s3d.material(s3d.wedge(f"spear_{sx}", 60, 60, 180, top=10), *GALV), x=sx, y=-120, z=920))
    asm = s3d.assembly("c12_rustbelt_barricade_metal", *parts)
    z_min = s3d.bbox(asm, "-X-Y-Z").origin.z
    return s3d.at(asm, z=-z_min) if abs(z_min) > 0.01 else asm
