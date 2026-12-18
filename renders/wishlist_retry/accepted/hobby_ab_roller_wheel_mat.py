"""Dual-wheel ab roller with foam knee pad (340x220x190 mm)."""
import sand3d as s3d

RUBBER = ("rubber", "#1E2024")
CHROME = ("chrome", "#D8DEE6")
FOAM_BLUE = ("foam", "#2A68C8")
FOAM_DARK = ("foam", "#32363E")


def build():
    parts = []
    with s3d.facets(12):
        for sx in (-1, 1):
            parts.append(s3d.at(s3d.material(s3d.cylinder(
                f"wheel_{sx}", 190, 44), *RUBBER), x=sx * 148, z=95, ry=90))
    parts.append(s3d.at(s3d.material(s3d.cylinder("axle", 24, 340), *CHROME),
                        z=95, ry=90))
    parts.append(s3d.at(s3d.material(s3d.box("handle_bar", 260, 30, 30), *FOAM_BLUE), z=80))
    parts.append(s3d.at(s3d.material(s3d.box("knee_mat", 340, 220, 20), *FOAM_DARK), z=0))
    return s3d.assembly("hobby_ab_roller_wheel_mat", *parts)
