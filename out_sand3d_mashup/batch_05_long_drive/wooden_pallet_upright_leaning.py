"""Weathered wooden pallet standing upright on its edge supported by a timber prop (1200x480x810 mm)."""
import sand3d as s3d

PINE = ("pine", "#8F6F4A")
DARK = ("oak", "#6E5236")


def build():
    parts = []
    # Pallet standing upright on its long edge
    for sx in (-520, 0, 520):
        parts.append(s3d.at(s3d.material(s3d.box(f"vert_{sx}", 110, 95, 800), *DARK), x=sx, z=0))
    for sz in (70, 235, 400, 565, 730):
        parts.append(s3d.at(s3d.material(s3d.box(f"slat_{sz}", 1200, 24, 115), *PINE), y=-58, z=sz - 55))
    # Rear angled timber prop beam stabilizing the upright pallet
    parts.append(s3d.at(s3d.material(s3d.box("prop_beam", 90, 90, 680), *DARK), y=240, z=0, rx=-26))
    asm = s3d.assembly("wooden_pallet_upright_leaning", *parts)
    z_min = s3d.bbox(asm, "-X-Y-Z").origin.z
    return s3d.at(asm, z=-z_min) if abs(z_min) > 0.01 else asm
