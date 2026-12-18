"""Portable tabletop salon hood hairdryer with clear visor."""
import sand3d as s3d

PLASTIC = ("plastic", "#EAECEF")
CHROME = ("chrome", "#D4DAE0")
GLASS = ("glass", "#E2F0FA")


def build():
    parts = []
    with s3d.facets(12):
        parts.append(s3d.material(s3d.cylinder("motor_base", 280, 50), *PLASTIC))
        parts.append(s3d.at(s3d.material(s3d.cylinder("chrome_neck", 48, 190), *CHROME), z=50))
        parts.append(s3d.at(s3d.material(s3d.cylinder("hood_rim", 290, 16), *PLASTIC), z=240))
        parts.append(s3d.at(s3d.material(s3d.cylinder("visor_hood", 260, 84), *GLASS), z=256))
    return s3d.assembly("salon_bonnet_tabletop", *parts)
