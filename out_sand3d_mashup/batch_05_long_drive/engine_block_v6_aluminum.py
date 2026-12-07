"""Compact 60-degree cast-aluminum V6 engine block with ribbed oil sump and timing cover (460x440x395 mm)."""
import sand3d as s3d

ALU = ("aluminium", "#ABB1B7")
DARK_ALU = ("aluminium", "#7A8086")
BLACK = ("painted_metal", "#282B30")


def build():
    parts = []
    parts.append(s3d.material(s3d.box("ribbed_sump", 420, 230, 85), *BLACK))
    parts.append(s3d.at(s3d.material(s3d.box("crankcase", 435, 245, 115), *ALU), z=85))
    # 60-degree V6 banks
    parts.append(s3d.at(s3d.material(s3d.box("bank_l", 415, 145, 180), *ALU), y=-88, z=170, rx=-30))
    parts.append(s3d.at(s3d.material(s3d.box("bank_r", 415, 145, 180), *ALU), y=88, z=170, rx=30))
    parts.append(s3d.at(s3d.material(s3d.box("timing_cover", 36, 310, 270), *DARK_ALU), x=-225, z=85))
    parts.append(s3d.at(s3d.material(s3d.box("plenum", 380, 175, 58), *DARK_ALU), z=335))
    asm = s3d.assembly("engine_block_v6_aluminum", *parts)
    z_min = s3d.bbox(asm, "-X-Y-Z").origin.z
    return s3d.at(asm, z=-z_min) if abs(z_min) > 0.01 else asm
