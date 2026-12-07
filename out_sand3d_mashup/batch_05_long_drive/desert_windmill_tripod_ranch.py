"""Slender 3-leg tripod steel ranch windmill with high-speed 6-blade rotor (1300x1650x3900 mm)."""
import sand3d as s3d

STEEL = ("steel", "#70757A")
RUST = ("steel", "#7A452A")
CREAM = ("painted_metal", "#C9BC9E")


def build():
    parts = []
    import math
    for i in range(3):
        ang = math.radians(i * 120)
        lx, ly = math.cos(ang) * 420, math.sin(ang) * 420
        parts.append(s3d.at(s3d.material(s3d.box(f"tleg_{i}", 46, 46, 3350), *STEEL), x=lx, y=ly, z=0, rz=i * 120, ry=6))
    for hz, r in ((950, 320), (1950, 230), (2950, 150)):
        with s3d.facets(6):
            parts.append(s3d.at(s3d.material(s3d.torus(f"ring_{hz}", r * 2, 26), *RUST), z=hz))
    parts.append(s3d.at(s3d.material(s3d.box("nacelle", 150, 280, 160), *RUST), z=3320))
    for i in range(6):
        parts.append(s3d.at(s3d.material(s3d.box(f"blade_{i}", 110, 14, 520), *CREAM), y=-190, z=3400, ry=i * 60))
    parts.append(s3d.at(s3d.material(s3d.box("tail_arm", 28, 920, 28), *STEEL), y=560, z=3395))
    parts.append(s3d.at(s3d.material(s3d.box("tail_fin", 16, 440, 360), *RUST), y=960, z=3230))
    asm = s3d.assembly("desert_windmill_tripod_ranch", *parts)
    z_min = s3d.bbox(asm, "-X-Y-Z").origin.z
    return s3d.at(asm, z=-z_min) if abs(z_min) > 0.01 else asm
