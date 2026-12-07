"""Derelict rusted desert windmill with missing rotor blades and bent tail vane (1450x1600x3450 mm)."""
import sand3d as s3d

RUST_HVY = ("steel", "#6E3B22")
GALV_OLD = ("steel", "#828588")


def build():
    parts = []
    for sx, ry in ((-380, 5), (380, -5)):
        for sy, rx in ((-380, -5), (380, 5)):
            parts.append(s3d.at(s3d.material(s3d.box(f"leg_{sx}_{sy}", 44, 44, 2950), *RUST_HVY), x=sx, y=sy, z=0, rx=rx, ry=ry))
    for hz, span in ((900, 680), (1900, 500)):
        parts.append(s3d.at(s3d.material(s3d.box(f"br_f_{hz}", span, 24, 24), *RUST_HVY), y=-span // 2, z=hz))
        parts.append(s3d.at(s3d.material(s3d.box(f"br_b_{hz}", span, 24, 24), *RUST_HVY), y=span // 2, z=hz))
    parts.append(s3d.at(s3d.material(s3d.box("head", 170, 280, 175), *RUST_HVY), z=2920))
    # Only 5 surviving blades out of 10 (gaps simulate storm damage)
    for ang in (0, 36, 108, 180, 252):
        parts.append(s3d.at(s3d.material(s3d.box(f"blade_{ang}", 105, 14, 490), *GALV_OLD), y=-200, z=3010, ry=ang))
    # Bent twisted tail boom & vane
    parts.append(s3d.at(s3d.material(s3d.box("bent_boom", 28, 860, 28), *RUST_HVY), x=95, y=510, z=2960, rz=16, rx=-14))
    parts.append(s3d.at(s3d.material(s3d.box("bent_vane", 16, 460, 350), *GALV_OLD), x=210, y=880, z=2740, rz=24, rx=-14))
    asm = s3d.assembly("desert_windmill_derelict_broken", *parts)
    z_min = s3d.bbox(asm, "-X-Y-Z").origin.z
    return s3d.at(asm, z=-z_min) if abs(z_min) > 0.01 else asm
