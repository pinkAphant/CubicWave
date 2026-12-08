"""20-ton H-frame hydraulic workshop press seated at z=0."""
import sand3d as s3d

BLUE = ("painted_metal", "#2E5A88")
RED = ("painted_metal", "#B82E26")
STEEL = ("steel", "#34383E")


def build():
    parts = []
    # Wide feet + twin upright C-channel posts
    for sx in (-320, 320):
        parts.append(s3d.at(s3d.material(s3d.box(f"foot_{sx}", 200, 640, 60), *BLUE), x=sx, z=0))
        parts.append(s3d.at(s3d.material(s3d.box(f"post_{sx}", 120, 120, 1600), *BLUE), x=sx, z=60))
    # Overhead beam
    parts.append(s3d.at(s3d.material(s3d.box("overhead_beam", 840, 160, 120), *BLUE), z=1660))
    # Pin-adjustable bolster bed
    parts.append(s3d.at(s3d.material(s3d.box("bolster_bed", 520, 420, 60), *STEEL), z=620))
    # Hydraulic bottle-jack ram
    with s3d.facets(12):
        parts.append(s3d.at(s3d.material(s3d.cylinder("bottle_jack", 180, 420), *RED), z=1240))
        parts.append(s3d.at(s3d.material(s3d.cylinder("ram_piston", 90, 220), *STEEL), z=1020))
    asm = s3d.assembly("welding_shop_press_20t", *parts)
    z_min = s3d.bbox(asm, "-X-Y-Z").origin.z
    return s3d.at(asm, z=-z_min) if abs(z_min) > 0.01 else asm
