"""Vinyl record care kit on walnut tray with brush, spray bottle, and stylus brush."""
import sand3d as s3d

WALNUT = ("walnut", "#5A3820")
VELVET = ("velvet", "#1E2024")
GLASS = ("glass", "#E6F4FA")
CHROME = ("chrome", "#D8DEE6")
BRASS = ("brass", "#D8A84E")


def build():
    parts = []
    # Walnut tray (160 x 110 x 16)
    tray = s3d.at(s3d.material(s3d.box("walnut_tray", 160, 110, 16), *WALNUT), z=0)
    parts.append(tray)

    # Curved velvet cleaning brush (110 x 36 x 24)
    brush_body = s3d.at(s3d.material(s3d.box("velvet_brush_body", 110, 36, 14), *VELVET), x=-18, y=-28, z=16)
    brush_handle = s3d.at(s3d.material(s3d.box("velvet_brush_handle", 44, 24, 12), *WALNUT), x=52, y=-28, z=16)
    parts.extend([brush_body, brush_handle])

    # Glass mist spray bottle (36 x 36 x 48)
    with s3d.facets(8):
        bottle = s3d.at(s3d.material(s3d.cylinder("mist_spray_bottle", 36, 32), *GLASS), x=-52, y=28, z=16)
        sprayer = s3d.at(s3d.material(s3d.cylinder("spray_nozzle", 16, 16), *CHROME), x=-52, y=28, z=48)
        parts.extend([bottle, sprayer])

    # Chrome stylus brush (16 x 16 x 20)
    stylus = s3d.at(s3d.material(s3d.box("stylus_brush", 16, 16, 20), *CHROME), x=52, y=28, z=16)
    parts.append(stylus)

    return s3d.assembly("hobby_record_cleaning_brush_kit", *parts)
