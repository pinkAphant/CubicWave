"""Heavy-base square crystal whiskey decanter with faceted glass stopper (110x110x245 mm)."""
import sand3d as s3d

GLASS = ("glass", "#EAF6FA")
WHISKEY = ("glass", "#C86414")


def build():
    parts = [
        s3d.chamfer(s3d.material(s3d.box("decanter_body", 108, 108, 155), *GLASS), 8),
        s3d.at(s3d.material(s3d.box("whiskey_fill", 90, 90, 96), *WHISKEY), z=16),
    ]
    with s3d.facets(10):
        parts.append(s3d.at(s3d.material(s3d.cylinder("decanter_neck", 42, 46), *GLASS), z=155))
        parts.append(s3d.at(s3d.material(s3d.sphere("crystal_stopper", 44), *GLASS), z=198))
    return s3d.assembly("lounge_decanter_crystal_whiskey", *parts)
