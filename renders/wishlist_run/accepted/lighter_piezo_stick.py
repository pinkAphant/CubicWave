"""Long-reach `plastic` (#2c588c) piezo utility stick lighter seated at z=0 with `chrome` (#b8c0c8) extended barrel and squeeze trigger."""
import sand3d as s3d

BLUE = ("plastic", "#2C588C")
CHROME = ("chrome", "#B8C0C8")
STEEL = ("steel", "#3A4048")


def build():
    parts = []
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("stick_body", 18, 148), *BLUE), z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("chrome_barrel", 14, 56), *CHROME), z=148))
        parts.append(s3d.at(s3d.material(s3d.cylinder("nozzle_tip", 10, 20), *STEEL), z=204))
    parts.append(s3d.at(s3d.material(s3d.box("squeeze_trigger", 10, 10, 48), *CHROME), y=-10, z=118))
    return s3d.assembly("lighter_piezo_stick", *parts)
