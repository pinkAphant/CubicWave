"""High-reach under-hoist tripod screw jack stand with spin-handle and U-saddle (580x580x1480 mm)."""
import sand3d as s3d

BLUE = ("painted_metal", "#2B568A")
STEEL = ("brushed_steel", "#969CA2")


def build():
    parts = []
    import math
    for i in range(3):
        ang = i * 120
        rad = math.radians(ang)
        parts.append(s3d.at(s3d.material(s3d.box(f"leg_{i}", 42, 42, 620), *BLUE), x=math.cos(rad) * 240, y=math.sin(rad) * 240, z=0, rz=ang, ry=-20))
    with s3d.facets(16):
        parts.append(s3d.at(s3d.material(s3d.cylinder("column", 68, 1180), *BLUE), z=40))
        parts.append(s3d.at(s3d.material(s3d.cylinder("screw_rod", 32, 260), *STEEL), z=1210))
        parts.append(s3d.at(s3d.material(s3d.cylinder("spin_bar", 20, 260), *STEEL), x=-130, z=1240, ry=90))
    parts.append(s3d.at(s3d.material(s3d.box("u_saddle", 145, 65, 32), *BLUE), z=1450))
    asm = s3d.assembly("garage_jack_underhoist_tripod", *parts)
    z_min = s3d.bbox(asm, "-X-Y-Z").origin.z
    return s3d.at(asm, z=-z_min) if abs(z_min) > 0.01 else asm
