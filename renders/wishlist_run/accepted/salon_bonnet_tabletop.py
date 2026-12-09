"""Portable tabletop salon hood hairdryer with telescoping chrome neck and clear visor."""
import sand3d as s3d

PLASTIC = ("plastic", "#EAECEF")
CHROME = ("chrome", "#D4DAE0")
GLASS = ("glass", "#E2F0FA")
DARK = ("plastic", "#23262C")


def build():
    parts = []
    with s3d.facets(22):
        # Weighted motor base seated at z=0
        base = s3d.at(s3d.material(s3d.cylinder("motor_base", 280, 110), *PLASTIC), z=0)
        # Telescoping chrome neck
        neck = s3d.at(s3d.material(s3d.cylinder("chrome_neck", 48, 140), *CHROME), z=110)
        # Clear glass visor hood (hollowed dome)
        hood_outer = s3d.at(s3d.cylinder("visor_hood", 260, 130), z=210)
        hood_cut = s3d.at(s3d.cylinder("visor_cut", 220, 110), z=200)
        hood = s3d.material(s3d.cut(hood_outer, hood_cut), *GLASS)
        # Top finial cap
        finial = s3d.at(s3d.material(s3d.cylinder("hood_finial", 64, 24), *DARK), z=316)
        parts.extend([base, neck, hood, finial])
    return s3d.assembly("salon_bonnet_tabletop", *parts)
