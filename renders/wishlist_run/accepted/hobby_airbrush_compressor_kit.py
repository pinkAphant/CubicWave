"""Compact hobby airbrush compressor with coiled hose and gravity-feed airbrush."""
import sand3d as s3d

BLUE = ("painted_metal", "#2A68C8")
BRASS = ("brass", "#D9AC3C")
RUBBER = ("rubber", "#1E2024")
CHROME = ("chrome", "#DCE2E8")


def build():
    parts = []
    with s3d.facets(12):
        parts.append(s3d.at(s3d.material(s3d.cylinder("compressor_tank", 140, 220), *BLUE), x=-60, z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("pressure_gauge", 48, 20), *BRASS), x=-60, y=-70, z=200, rx=90))
        parts.append(s3d.at(s3d.material(s3d.torus("coiled_hose", 110, 14), *RUBBER), x=70, y=0, z=110, ry=90))
        parts.append(s3d.at(s3d.material(s3d.cylinder("airbrush_body", 18, 130), *CHROME), x=70, y=0, z=170))
        parts.append(s3d.at(s3d.material(s3d.cone("airbrush_nose", 18, 30, d2=4), *CHROME), x=70, y=0, z=300))
        parts.append(s3d.at(s3d.material(s3d.cylinder("airbrush_paint_cup", 36, 50), *CHROME), x=70, y=0, z=220))
    return s3d.assembly("hobby_airbrush_compressor_kit", *parts)
