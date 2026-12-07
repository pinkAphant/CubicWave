"""Pair of universal aluminum aero roof crossbars with rubberized clamp towers (1280x900x135 mm)."""
import sand3d as s3d

ALU = ("aluminium", "#A8B0B6")
CLAMP = ("rubber", "#222426")


def build():
    parts = []
    for idx, sy in enumerate((-420, 420), 1):
        parts.append(s3d.at(s3d.chamfer(s3d.material(s3d.box(f"bar_{idx}", 1280, 56, 26), *ALU), 6), y=sy, z=108))
        for sx in (-490, 490):
            parts.append(s3d.at(s3d.material(s3d.box(f"pad_{idx}_{sx}", 60, 72, 18), *CLAMP), x=sx, y=sy, z=0))
            parts.append(s3d.at(s3d.material(s3d.box(f"tower_{idx}_{sx}", 46, 56, 102), *CLAMP), x=sx, y=sy, z=16))
    asm = s3d.assembly("roof_rack_twin_crossbars", *parts)
    z_min = s3d.bbox(asm, "-X-Y-Z").origin.z
    return s3d.at(asm, z=-z_min) if abs(z_min) > 0.01 else asm
