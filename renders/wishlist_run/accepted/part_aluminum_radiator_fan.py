"""Aluminium racing radiator with twin electric cooling fans."""
import sand3d as s3d

ALU = ("aluminium", "#C8D0D6")
CHROME = ("chrome", "#CFD6DC")
PLASTIC = ("plastic", "#242628")

W, D, H = 740, 140, 540


def build():
    parts = []
    # Finned aluminium core (740 x 100 x 540)
    core = s3d.at(s3d.material(s3d.box("radiator_core", 740, 100, 540), *ALU), y=20, z=0)
    parts.append(core)

    # Chrome filler neck cap on top
    with s3d.facets(10):
        neck = s3d.at(s3d.material(s3d.cylinder("filler_neck", 48, 36), *CHROME), x=-240, y=20, z=504)
        parts.append(neck)

    # Twin shrouded electric cooling fans mounted on front (-Y)
    for fx in (-185, 185):
        shroud = s3d.at(s3d.material(s3d.box(f"fan_shroud_{fx}", 340, 24, 340), *PLASTIC), x=fx, y=-44, z=100)
        parts.append(shroud)
        with s3d.facets(10):
            hub = s3d.at(s3d.material(s3d.cylinder(f"fan_hub_{fx}", 90, 20), *PLASTIC), x=fx, y=-56, z=270, rx=90)
            parts.append(hub)
            for i in range(6):
                blade = s3d.at(s3d.material(s3d.box(f"fan_blade_{fx}_{i}", 110, 12, 36), *PLASTIC), x=fx, y=-62, z=252, ry=i * 60)
                parts.append(blade)

    return s3d.assembly("part_aluminum_radiator_fan", *parts)
