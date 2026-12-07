"""Improvised wasteland 4-sail sheet-metal wind turbine on welded pipe tower (1850x1450x3350 mm)."""
import sand3d as s3d

PIPE = ("steel", "#585C60")
SAIL_RUST = ("painted_metal", "#8C4228")
SAIL_BLU = ("painted_metal", "#385E7A")


def build():
    parts = []
    with s3d.facets(12):
        parts.append(s3d.material(s3d.cylinder("base_drum", 520, 140), *PIPE))
        parts.append(s3d.at(s3d.material(s3d.cylinder("mast", 135, 2550), *PIPE), z=140))
        # 3 guy-strut legs
        for ang in (0, 120, 240):
            parts.append(s3d.at(s3d.material(s3d.box(f"strut_{ang}", 42, 42, 1380), *PIPE), x=320, z=0, rz=ang, ry=-16))
    parts.append(s3d.at(s3d.material(s3d.box("alt_housing", 210, 340, 210), *PIPE), z=2650))
    # 4 wide corrugated scrap-metal sails
    for idx, (ang, mat) in enumerate(((0, SAIL_RUST), (90, SAIL_BLU), (180, SAIL_RUST), (270, SAIL_BLU))):
        parts.append(s3d.at(s3d.material(s3d.box(f"arm_{idx}", 32, 24, 860), *PIPE), y=-200, z=2755, ry=ang))
        parts.append(s3d.at(s3d.material(s3d.box(f"sail_{idx}", 280, 18, 620), *mat), y=-215, z=2755, ry=ang))
    parts.append(s3d.at(s3d.material(s3d.box("tail_fin", 18, 520, 380), *SAIL_RUST), y=740, z=2580))
    asm = s3d.assembly("desert_windmill_scrap_4sail", *parts)
    z_min = s3d.bbox(asm, "-X-Y-Z").origin.z
    return s3d.at(asm, z=-z_min) if abs(z_min) > 0.01 else asm
