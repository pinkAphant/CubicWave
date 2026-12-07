"""Roadside mailbox embedded in a weathered stacked concrete cinderblock pillar (460x560x1360 mm)."""
import sand3d as s3d

BLOCK = ("concrete", "#9A968C")
CAP = ("concrete", "#B2ACA0")
BOX_BLK = ("painted_metal", "#282A2E")


def build():
    parts = []
    parts.append(s3d.material(s3d.box("pillar_lower", 440, 440, 1020), *BLOCK))
    parts.append(s3d.at(s3d.material(s3d.box("pillar_upper", 440, 440, 290), *BLOCK), z=1020))
    parts.append(s3d.at(s3d.material(s3d.box("pillar_cap", 490, 490, 50), *CAP), z=1310))
    # Recessed black mailbox protruding slightly from front
    parts.append(s3d.at(s3d.material(s3d.box("mb_front", 215, 530, 215), *BOX_BLK), y=-45, z=1050))
    asm = s3d.assembly("roadside_mailbox_cinderblock_pillar", *parts)
    z_min = s3d.bbox(asm, "-X-Y-Z").origin.z
    return s3d.at(asm, z=-z_min) if abs(z_min) > 0.01 else asm
