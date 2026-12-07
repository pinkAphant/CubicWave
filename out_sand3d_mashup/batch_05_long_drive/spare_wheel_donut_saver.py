"""Compact narrow donut space-saver spare tire on warning-yellow rim (520x520x120 mm)."""
import sand3d as s3d

TIRE = ("rubber", "#202224")
WARN_YEL = ("painted_metal", "#D6A822")
STEEL = ("steel", "#45484C")


def build():
    parts = []
    with s3d.facets(24):
        parts.append(s3d.material(s3d.tube("donut_tire", 520, 340, 120), *TIRE))
        parts.append(s3d.at(s3d.material(s3d.torus("lip_b", 430, 32), *TIRE), z=0))
        parts.append(s3d.at(s3d.material(s3d.torus("lip_t", 430, 32), *TIRE), z=88))
        parts.append(s3d.at(s3d.material(s3d.cylinder("yellow_rim", 348, 98), *WARN_YEL), z=11))
        for ang in (0, 72, 144, 216, 288):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"lug_{ang}", 18, 16), *STEEL), x=58, z=104, rz=ang))
    asm = s3d.assembly("spare_wheel_donut_saver", *parts)
    z_min = s3d.bbox(asm, "-X-Y-Z").origin.z
    return s3d.at(asm, z=-z_min) if abs(z_min) > 0.01 else asm
