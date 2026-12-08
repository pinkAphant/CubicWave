"""Stylized low-poly line array (dj monitor pair) seated at z=0."""
import sand3d as s3d

DARK = ("painted_metal", "#1d2024")
YELLOW = ("painted_metal", "#e8c020")
STEEL = ("steel", "#2a2e33")


def build():
    parts = []
    for sx in (-1, 1):
        x = sx * 210
        parts.append(s3d.material(s3d.box(f"stand_base_{sx}", 300, 420, 30), *STEEL))
        parts.append(s3d.at(s3d.material(s3d.box(f"stand_post_{sx}", 60, 60, 620), *STEEL), x=x, z=30))
        parts.append(s3d.at(s3d.material(s3d.box(f"stand_plate_{sx}", 260, 260, 20), *STEEL), x=x, z=650))
        parts.append(s3d.at(s3d.material(s3d.box(f"cabinet_{sx}", 340, 300, 680), *DARK), x=x, z=670))
        with s3d.facets(12):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"woofer_{sx}", 220, 24), *YELLOW), x=x, y=-150, z=900, rx=90))
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"tweeter_{sx}", 90, 24), *YELLOW), x=x, y=-150, z=1220, rx=90))
    return s3d.assembly("ev_line_array_dj_monitor_pair", *parts)
