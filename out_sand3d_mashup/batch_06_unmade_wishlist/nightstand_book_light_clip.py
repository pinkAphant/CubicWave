"""Flexible gooseneck clip-on LED book reading light (110x55x145 mm)."""
import sand3d as s3d

BLACK = ("plastic", "#23262C")
NECK = ("rubber", "#2E323A")
LED = ("light", "#FFF2B2")


def build():
    parts = [
        s3d.chamfer(s3d.material(s3d.box("clip_base", 68, 38, 22), *BLACK), 3),
        s3d.at(s3d.chamfer(s3d.material(s3d.box("clip_jaw", 64, 34, 10), *BLACK), 2), x=-6, z=24, ry=-8),
        s3d.at(s3d.chamfer(s3d.material(s3d.box("lamp_head", 58, 28, 12), *BLACK), 3), x=-24, z=132, ry=18),
        s3d.at(s3d.material(s3d.box("led_strip", 46, 20, 4), *LED), x=-24, z=128, ry=18),
    ]
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("gooseneck", 9, 108), *NECK), x=16, z=22, ry=-18))
    return s3d.assembly("nightstand_book_light_clip", *parts)
