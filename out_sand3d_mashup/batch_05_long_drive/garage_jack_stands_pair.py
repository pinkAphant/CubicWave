"""Pair of 3-ton pyramidal welded steel ratcheting axle jack stands (520x240x430 mm)."""
import sand3d as s3d

STAND_ORG = ("painted_metal", "#C65A24")
CAST = ("steel", "#3E4246")


def build():
    parts = []
    for sx in (-165, 165):
        # 4-sided pyramid base
        parts.append(s3d.at(s3d.material(s3d.cone(f"pyr_{sx}", 245, 265, d2=95), *STAND_ORG), x=sx, z=0))
        # Ratcheting cast-iron toothed post + V-saddle
        parts.append(s3d.at(s3d.material(s3d.box(f"post_{sx}", 46, 46, 175), *CAST), x=sx, z=235))
        parts.append(s3d.at(s3d.material(s3d.box(f"saddle_{sx}", 115, 56, 26), *CAST), x=sx, z=405))
        parts.append(s3d.at(s3d.material(s3d.box(f"pawl_{sx}", 68, 22, 24), *CAST), x=sx + 48, z=255))
    asm = s3d.assembly("garage_jack_stands_pair", *parts)
    z_min = s3d.bbox(asm, "-X-Y-Z").origin.z
    return s3d.at(asm, z=-z_min) if abs(z_min) > 0.01 else asm
