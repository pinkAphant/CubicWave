"""Heavy inline-6 diesel truck engine block with 6 bores and side injection pump (820x320x460 mm)."""
import sand3d as s3d

DIESEL_GRN = ("painted_metal", "#3B5E4A")
IRON = ("steel", "#4C4E52")
STEEL = ("brushed_steel", "#8C9298")


def build():
    parts = []
    parts.append(s3d.material(s3d.box("deep_sump", 780, 290, 130), *IRON))
    block = s3d.at(s3d.material(s3d.box("i6_block", 800, 275, 315), *DIESEL_GRN), z=130)
    with s3d.facets(14):
        bores = [s3d.at(s3d.cylinder(f"bore_{i}", 96, 220), x=-310 + i * 124, z=240) for i in range(6)]
    parts.append(s3d.cut(block, *bores))
    # Side mechanical diesel injection pump + fuel lines
    parts.append(s3d.at(s3d.material(s3d.box("inj_pump", 280, 95, 135), *STEEL), x=-60, y=-165, z=205))
    with s3d.facets(12):
        parts.append(s3d.at(s3d.material(s3d.cylinder("oil_filter", 92, 155), *IRON), x=230, y=-165, z=150))
    asm = s3d.assembly("engine_block_inline6_diesel", *parts)
    z_min = s3d.bbox(asm, "-X-Y-Z").origin.z
    return s3d.at(asm, z=-z_min) if abs(z_min) > 0.01 else asm
