"""Padded leather car-visor magnetic sunglasses clip with chrome spring clamp."""
import sand3d as s3d

LEATHER = ("leather", "#2C3038")
CHROME = ("chrome", "#D4DAE0")
RUBBER = ("rubber", "#1E2024")


def build():
    parts = []
    # Leather padded clip body seated at z=0
    parts.append(s3d.at(s3d.material(s3d.box("leather_clip_body", 42, 18, 36), *LEATHER), y=29, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("leather_clip_jaw", 38, 14, 12), *LEATHER), y=12, z=0))
    # Chrome spring clamp jaw and hinge pin
    parts.append(s3d.at(s3d.material(s3d.box("chrome_spring_jaw", 34, 12, 10), *CHROME), y=0, z=2))
    parts.append(s3d.at(s3d.material(s3d.box("chrome_hinge_pin", 40, 8, 8), *CHROME), y=18, z=14))
    # Soft rubber magnetic sunglasses pad
    parts.append(s3d.at(s3d.material(s3d.box("magnetic_rubber_pad", 36, 10, 22), *RUBBER), y=-11, z=8))
    asm = s3d.assembly("sunglasses_visor_clip", *parts)
    z_min = s3d.bbox(asm, "-X-Y-Z").origin.z
    return s3d.at(asm, z=-z_min) if abs(z_min) > 0.01 else asm
