"""Vinyl record care kit on walnut tray with brush, spray bottle, and stylus brush."""
import sand3d as s3d

WALNUT = ("walnut", "#5A3820")
VELVET = ("velvet", "#1E2024")
GLASS = ("glass", "#E6F4FA")
CHROME = ("chrome", "#D8DEE6")


def build():
    parts = []
    tray = s3d.at(s3d.material(s3d.box("walnut_tray", 160, 110, 14), *WALNUT), z=0)
    parts.append(tray)

    with s3d.facets(8):
        brush_handle = s3d.at(s3d.material(s3d.cylinder("brush_handle", 22, 104), *WALNUT), x=-62, y=-32, z=24, ry=90)
        brush_head = s3d.at(s3d.material(s3d.box("velvet_brush", 28, 26, 14), *VELVET), x=52, y=-32, z=14)
        parts.extend([brush_handle, brush_head])

        spray_bottle = s3d.at(s3d.material(s3d.cylinder("mist_spray_bottle", 34, 56), *GLASS), x=-34, y=24, z=14)
        spray_neck = s3d.at(s3d.material(s3d.cylinder("spray_nozzle", 14, 18), *CHROME), x=-34, y=24, z=70)
        parts.extend([spray_bottle, spray_neck])

        stylus_brush = s3d.at(s3d.material(s3d.cylinder("stylus_brush", 16, 72), *CHROME), x=24, y=24, z=22, ry=90)
        parts.append(stylus_brush)

    return s3d.assembly("hobby_record_cleaning_brush_kit", *parts)
