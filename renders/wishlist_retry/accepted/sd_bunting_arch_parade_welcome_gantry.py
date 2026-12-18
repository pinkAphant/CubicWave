"""2400x380x2350 mm July 4th street parade bunting arch seated at z=0."""
import sand3d as s3d

PINE = ("pine", "#F2EEE8")
BLUE = ("painted_metal", "#2452B8")
YELLOW = ("painted_metal", "#FFE048")
RED = ("fabric", "#D82228")


def build():
    parts = []
    for sx in (-1, 1):
        parts.append(s3d.material(s3d.at(s3d.box(f"col_base_{sx}", 380, 380, 120), x=sx * 1010, z=0), *PINE))
        parts.append(s3d.material(s3d.at(s3d.box(f"col_{sx}", 160, 160, 1900), x=sx * 1010, z=120), *PINE))
    parts.append(s3d.material(s3d.at(s3d.box("arch_beam", 2400, 180, 220), z=2020), *BLUE))
    parts.append(s3d.material(s3d.at(s3d.box("arch_crown", 2400, 220, 110), z=2240), *BLUE))
    for i, sx in enumerate((-1, 1)):
        parts.append(s3d.material(s3d.at(s3d.box(f"swag_{i}", 420, 20, 120), x=sx * 620, y=-100, z=2060), *RED))
    for i, sx in enumerate((-1, 0, 1)):
        parts.append(s3d.material(s3d.at(s3d.box(f"star_{i}", 90, 20, 90), x=sx * 300, y=-100, z=2085), *YELLOW))
    return s3d.assembly("sd_bunting_arch_parade_welcome_gantry", *parts)
