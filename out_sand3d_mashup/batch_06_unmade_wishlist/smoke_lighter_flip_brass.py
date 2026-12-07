"""Brushed-brass flip-top windproof lighter with open lid and flint wheel (38x16x76 mm)."""
import sand3d as s3d

BRASS = ("brass", "#E0B43E")
STEEL = ("chrome", "#D8DEE6")


def build():
    parts = [
        s3d.chamfer(s3d.material(s3d.box("lighter_case", 36, 14, 38), *BRASS), 2),
        s3d.at(s3d.material(s3d.box("chimney_guard", 16, 11, 18), *STEEL), x=-6, z=38),
        s3d.at(s3d.chamfer(s3d.material(s3d.box("flip_lid_open", 36, 14, 22), *BRASS), 2), x=24, z=44, ry=55),
    ]
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("flint_wheel", 10, 6), *STEEL), x=8, y=-3, z=46, rx=90))
    return s3d.assembly("smoke_lighter_flip_brass", *parts)
