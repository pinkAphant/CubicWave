"""Painted carnival carousel horse on brass pole seated at z=0 (480x960x1450 mm)."""
import sand3d as s3d

CONCRETE = ("concrete", "#D6CFC2")
BRASS = ("brass", "#E2B644")
HORSE = ("painted_metal", "#F2EBE0")
GILT = ("painted_metal", "#D8A84E")


def build():
    parts = []
    with s3d.facets(12):
        parts.append(s3d.material(s3d.cylinder("carousel_base", 480, 60), *CONCRETE))
        parts.append(s3d.at(s3d.material(s3d.cylinder("brass_pole", 48, 1390), *BRASS), z=60))
    # prancing horse body, neck, head, legs, tail
    parts.append(s3d.at(s3d.material(s3d.box("horse_body", 180, 420, 200), *HORSE), z=620))
    parts.append(s3d.at(s3d.material(s3d.box("horse_neck", 120, 140, 260), *HORSE), y=-180, z=760, rx=-20))
    parts.append(s3d.at(s3d.material(s3d.box("horse_head", 110, 220, 120), *HORSE), y=-300, z=960))
    parts.append(s3d.at(s3d.material(s3d.box("horse_mane", 40, 160, 200), *GILT), y=-140, z=880, rx=-20))
    for i, (lx, ly) in enumerate(((-60, -140), (60, -140), (-60, 140), (60, 140))):
        parts.append(s3d.at(s3d.material(s3d.box(f"horse_leg_{i}", 60, 60, 560), *HORSE), x=lx, y=ly, z=60))
    parts.append(s3d.at(s3d.material(s3d.box("horse_tail", 60, 60, 260), *GILT), y=230, z=640, rx=25))
    return s3d.assembly("wf_carnival_carousel_mini_pony", *parts)
