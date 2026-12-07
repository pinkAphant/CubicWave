"""Stripped rusted engine block resting on two weathered pine cribbing timbers (560x420x420 mm)."""
import sand3d as s3d

PINE = ("pine", "#8F6F4A")
RUST_IRON = ("steel", "#6B3D24")
DARK_IRON = ("steel", "#453328")


def build():
    parts = []
    # Two timber cribbing blocks on ground
    for sx in (-175, 175):
        parts.append(s3d.at(s3d.material(s3d.box(f"timber_{sx}", 120, 420, 95), *PINE), x=sx, z=0))
    # Stripped rusty engine block sitting across timbers
    block = s3d.at(s3d.material(s3d.box("rust_block", 480, 240, 310), *RUST_IRON), z=95)
    with s3d.facets(14):
        bores = [s3d.at(s3d.cylinder(f"bore_{i}", 86, 200), x=-150 + i * 100, z=215) for i in range(4)]
    parts.append(s3d.cut(block, *bores))
    parts.append(s3d.at(s3d.material(s3d.box("side_boss", 380, 36, 95), *DARK_IRON), y=-132, z=175))
    asm = s3d.assembly("engine_block_timber_cribbing", *parts)
    z_min = s3d.bbox(asm, "-X-Y-Z").origin.z
    return s3d.at(asm, z=-z_min) if abs(z_min) > 0.01 else asm
