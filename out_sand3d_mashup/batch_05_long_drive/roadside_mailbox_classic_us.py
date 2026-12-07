"""Classic rusted rural arched-top tin mailbox on weathered 4x4 timber post with red flag (240x540x1280 mm)."""
import sand3d as s3d

PINE = ("pine", "#8A6D4A")
TIN = ("steel", "#7D8084")
FLAG_RED = ("painted_metal", "#B82E26")


def build():
    parts = []
    parts.append(s3d.material(s3d.box("wood_post", 96, 96, 1060), *PINE))
    parts.append(s3d.at(s3d.material(s3d.box("mount_plank", 180, 480, 28), *PINE), z=1045))
    parts.append(s3d.at(s3d.material(s3d.box("brace", 64, 240, 44), *PINE), y=-100, z=930, rx=40))
    # Arched-top tin mailbox body
    parts.append(s3d.at(s3d.material(s3d.box("box_lower", 210, 510, 125), *TIN), z=1073))
    with s3d.facets(16):
        parts.append(s3d.at(s3d.material(s3d.cylinder("box_arch", 210, 510), *TIN), y=255, z=1180, rx=90))
    # Red signal flag raised on side
    parts.append(s3d.at(s3d.material(s3d.box("flag_stem", 12, 18, 135), *FLAG_RED), x=112, y=-150, z=1145))
    parts.append(s3d.at(s3d.material(s3d.box("flag_tip", 12, 58, 42), *FLAG_RED), x=112, y=-125, z=1238))
    asm = s3d.assembly("roadside_mailbox_classic_us", *parts)
    z_min = s3d.bbox(asm, "-X-Y-Z").origin.z
    return s3d.at(asm, z=-z_min) if abs(z_min) > 0.01 else asm
