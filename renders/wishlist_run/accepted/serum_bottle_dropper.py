"""Frosted glass skincare dropper serum bottle with chrome collar and rubber bulb."""
import sand3d as s3d

GLASS = ("glass", "#DCEEE8")
CHROME = ("chrome", "#D6DCE2")
RUBBER = ("rubber", "#F0F2F5")


def build():
    with s3d.facets(20):
        body = s3d.at(s3d.cylinder("frosted_glass_body", 42, 64), z=0)
        collar = s3d.at(s3d.cylinder("chrome_screw_collar", 34, 18), z=64)
        bulb = s3d.at(s3d.cylinder("rubber_pipette_bulb", 28, 36), z=82)
        parts = [s3d.material(body, *GLASS), s3d.material(collar, *CHROME), s3d.material(bulb, *RUBBER)]
    return s3d.assembly("serum_bottle_dropper", *parts)
