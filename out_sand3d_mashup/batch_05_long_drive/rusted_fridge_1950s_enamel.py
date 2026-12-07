"""1950s rounded-shoulder mint-enamel refrigerator with chrome latch and rusted bottom skirt (740x680x1540 mm)."""
import sand3d as s3d

MINT = ("painted_metal", "#8BA89C")
RUST = ("steel", "#6E3F26")
CHROME = ("chrome", "#CFD6DC")


def build():
    parts = []
    parts.append(s3d.material(s3d.box("rust_skirt", 720, 650, 120), *RUST))
    body = s3d.at(s3d.chamfer(s3d.material(s3d.box("fridge_body", 740, 620, 1420), *MINT), 48), y=20, z=120)
    parts.append(body)
    door = s3d.at(s3d.chamfer(s3d.material(s3d.box("fridge_door", 725, 85, 1350), *MINT), 36), y=-300, z=145)
    parts.append(door)
    # Heavy chrome pull latch & badge
    parts.append(s3d.at(s3d.material(s3d.box("chrome_handle", 36, 58, 220), *CHROME), x=-290, y=-355, z=860))
    parts.append(s3d.at(s3d.material(s3d.box("badge", 180, 14, 34), *CHROME), y=-344, z=1290))
    asm = s3d.assembly("rusted_fridge_1950s_enamel", *parts)
    z_min = s3d.bbox(asm, "-X-Y-Z").origin.z
    return s3d.at(asm, z=-z_min) if abs(z_min) > 0.01 else asm
