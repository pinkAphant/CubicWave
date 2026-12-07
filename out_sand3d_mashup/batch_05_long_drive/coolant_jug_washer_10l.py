"""Translucent blue 10L windshield washer fluid carboy with central carry handle (235x195x310 mm)."""
import sand3d as s3d

BLUE_JUG = ("glass", "#4DA6D6")
CAP_WHT = ("plastic", "#E2E0D8")


def build():
    parts = []
    body = s3d.chamfer(s3d.material(s3d.box("carboy_body", 235, 195, 235), *BLUE_JUG), 18)
    parts.append(body)
    parts.append(s3d.at(s3d.chamfer(s3d.material(s3d.box("carboy_top", 195, 160, 42), *BLUE_JUG), 12), z=225))
    # Center carry handle
    parts.append(s3d.at(s3d.material(s3d.box("h_bar", 110, 28, 20), *BLUE_JUG), x=-30, z=286))
    parts.append(s3d.at(s3d.material(s3d.box("h_p1", 22, 28, 34), *BLUE_JUG), x=-76, z=258))
    parts.append(s3d.at(s3d.material(s3d.box("h_p2", 22, 28, 34), *BLUE_JUG), x=16, z=258))
    with s3d.facets(14):
        parts.append(s3d.at(s3d.material(s3d.cylinder("neck", 44, 24), *BLUE_JUG), x=68, z=262))
        parts.append(s3d.at(s3d.material(s3d.cylinder("cap", 50, 24), *CAP_WHT), x=68, z=284))
    asm = s3d.assembly("coolant_jug_washer_10l", *parts)
    z_min = s3d.bbox(asm, "-X-Y-Z").origin.z
    return s3d.at(asm, z=-z_min) if abs(z_min) > 0.01 else asm
