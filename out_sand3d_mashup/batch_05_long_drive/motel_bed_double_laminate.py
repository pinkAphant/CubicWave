"""Double-size roadside desert motel bed with 1970s faux-wood headboard and quilted bedspread (1480x2080x1040 mm)."""
import sand3d as s3d

WALNUT = ("walnut", "#6E482C")
STEEL = ("steel", "#45484C")
SPREAD = ("fabric", "#966042")
PILLOW = ("fabric", "#CFC8B8")


def build():
    parts = []
    for sx in (-660, 660):
        for sy in (-940, 940):
            parts.append(s3d.at(s3d.material(s3d.box(f"leg_{sx}_{sy}", 48, 48, 185), *STEEL), x=sx, y=sy, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("box_spring", 1420, 1960, 210), *STEEL), z=185))
    parts.append(s3d.at(s3d.chamfer(s3d.material(s3d.box("mattress", 1440, 1980, 235), *SPREAD), 28), z=395))
    # Tall 1970s laminated walnut motel headboard
    parts.append(s3d.at(s3d.material(s3d.box("headboard", 1480, 54, 1040), *WALNUT), y=1010, z=0))
    for px in (-340, 340):
        parts.append(s3d.at(s3d.chamfer(s3d.material(s3d.box(f"pil_{px}", 560, 360, 115), *PILLOW), 34), x=px, y=720, z=625))
    asm = s3d.assembly("motel_bed_double_laminate", *parts)
    z_min = s3d.bbox(asm, "-X-Y-Z").origin.z
    return s3d.at(asm, z=-z_min) if abs(z_min) > 0.01 else asm
