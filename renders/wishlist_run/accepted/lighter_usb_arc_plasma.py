"""Rechargeable dual-arc plasma lighter with flip lid and violet arcs."""
import sand3d as s3d

SLATE = ("painted_metal", "#384452")
CHROME = ("chrome", "#D8DEE6")
ARC = ("light", "#A866FF")


def build():
    parts = []
    body = s3d.at(s3d.material(s3d.box("plasma_lighter_body", 36, 14, 52), *SLATE), z=0)
    parts.append(body)
    with s3d.facets(8):
        for sx in (-1, 1):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"arc_prong_{sx}", 4, 14), *CHROME), x=sx * 8, z=52))
            parts.append(s3d.at(s3d.material(s3d.sphere(f"arc_plasma_{sx}", 10), *ARC), x=sx * 8, z=64))
    lid = s3d.at(s3d.material(s3d.box("flip_lid", 36, 14, 10), *SLATE), z=52)
    parts.append(lid)
    return s3d.assembly("lighter_usb_arc_plasma", *parts)
