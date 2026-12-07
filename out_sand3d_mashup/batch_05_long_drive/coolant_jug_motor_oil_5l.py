"""Tall 5L dark-grey motor oil bottle with angled filler spout and side grip (185x125x335 mm)."""
import sand3d as s3d

BOTTLE = ("plastic", "#3A3E44")
CAP_RED = ("plastic", "#C42E28")
STRIPE = ("plastic", "#D49E2A")


def build():
    parts = []
    body = s3d.chamfer(s3d.material(s3d.box("oil_body", 185, 125, 260), *BOTTLE), 14)
    cut_h = s3d.at(s3d.box("grip_cut", 34, 150, 95), x=-58, z=135)
    parts.append(s3d.cut(body, cut_h))
    parts.append(s3d.at(s3d.material(s3d.wedge("top_slope", 185, 125, 45, top=60), *BOTTLE), z=255))
    parts.append(s3d.at(s3d.material(s3d.box("label_band", 120, 6, 95), *STRIPE), x=16, y=-63, z=90))
    with s3d.facets(14):
        parts.append(s3d.at(s3d.material(s3d.cylinder("neck", 34, 30), *BOTTLE), x=52, z=285))
        parts.append(s3d.at(s3d.material(s3d.cylinder("cap", 40, 22), *CAP_RED), x=52, z=312))
    asm = s3d.assembly("coolant_jug_motor_oil_5l", *parts)
    z_min = s3d.bbox(asm, "-X-Y-Z").origin.z
    return s3d.at(asm, z=-z_min) if abs(z_min) > 0.01 else asm
