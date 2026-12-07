"""Complete vintage carbureted car engine with chrome round air-cleaner pan and belt pulleys (580x440x610 mm)."""
import sand3d as s3d

BLUE_ENG = ("painted_metal", "#2B568A")
CHROME = ("chrome", "#CFD6DC")
BELT = ("rubber", "#222426")
ALU = ("aluminium", "#A2A8AE")


def build():
    parts = []
    parts.append(s3d.material(s3d.box("sump", 490, 240, 115), *BLUE_ENG))
    parts.append(s3d.at(s3d.material(s3d.box("block", 510, 260, 225), *BLUE_ENG), z=115))
    parts.append(s3d.at(s3d.material(s3d.box("head", 500, 250, 95), *ALU), z=340))
    parts.append(s3d.at(s3d.material(s3d.box("carb_body", 125, 115, 78), *ALU), z=435))
    with s3d.facets(20):
        # Iconic round chrome air cleaner pan + snorkel
        parts.append(s3d.at(s3d.material(s3d.cylinder("air_pan", 320, 88), *CHROME), z=512))
        parts.append(s3d.at(s3d.material(s3d.cylinder("snorkel", 64, 155), *CHROME), x=145, z=552, ry=90))
        # Front pulleys & alternator
        parts.append(s3d.at(s3d.material(s3d.cylinder("pulley_main", 135, 34), *BELT), x=-272, z=155, ry=90))
        parts.append(s3d.at(s3d.material(s3d.cylinder("pulley_fan", 95, 34), *BELT), x=-272, z=300, ry=90))
        parts.append(s3d.at(s3d.material(s3d.cylinder("alternator", 120, 125), *ALU), x=-195, y=175, z=275, ry=90))
    asm = s3d.assembly("engine_block_carbureted_aircleaner", *parts)
    z_min = s3d.bbox(asm, "-X-Y-Z").origin.z
    return s3d.at(asm, z=-z_min) if abs(z_min) > 0.01 else asm
