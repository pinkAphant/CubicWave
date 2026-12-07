"""Cast-iron inline-4 engine block with 4 machined cylinder bores, freeze plugs, and oil flange (510x260x340 mm)."""
import sand3d as s3d

IRON = ("steel", "#5C3A28")
MACHINED = ("brushed_steel", "#9CA2A8")
BRASS = ("brass", "#B58E3E")


def build():
    parts = []
    # Oil pan skirt & lower crankcase
    parts.append(s3d.material(s3d.box("pan_flange", 495, 250, 24), *IRON))
    parts.append(s3d.at(s3d.material(s3d.box("crankcase", 470, 225, 115), *IRON), z=24))
    # Upper cylinder deck with 4 bored cylinders
    deck = s3d.at(s3d.material(s3d.box("cyl_block", 455, 195, 195), *IRON), z=135)
    with s3d.facets(16):
        bores = [s3d.at(s3d.cylinder(f"bore_{i}", 84, 210), x=-150 + i * 100, z=130) for i in range(4)]
    parts.append(s3d.cut(deck, *bores))
    # Front timing plate & rear bellhousing flange
    parts.append(s3d.at(s3d.material(s3d.box("front_plate", 22, 215, 290), *MACHINED), x=-242, z=24))
    with s3d.facets(16):
        parts.append(s3d.at(s3d.material(s3d.cylinder("bell_flange", 260, 26), *IRON), x=235, z=140, ry=90))
        for i in range(4):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"plug_{i}", 34, 12), *BRASS), x=-150 + i * 100, y=-100, z=235, rx=90))
    asm = s3d.assembly("engine_block_inline4_iron", *parts)
    z_min = s3d.bbox(asm, "-X-Y-Z").origin.z
    return s3d.at(asm, z=-z_min) if abs(z_min) > 0.01 else asm
