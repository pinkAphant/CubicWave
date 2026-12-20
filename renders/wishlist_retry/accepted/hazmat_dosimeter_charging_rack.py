"""10-bay radiation dosimeter charging dock seated at z=0."""
import sand3d as s3d

STEEL = ("painted_metal", "#4C5258")
DARK = ("plastic", "#222428")
GREEN = ("light", "#44DD66")
RED = ("light", "#FF4444")


def build():
    parts = []
    # Base plinth at z=0..24
    parts.append(s3d.at(s3d.material(s3d.box("dock_plinth", 640, 280, 24), *STEEL), z=0))
    # Sloped console body (z=24..380)
    parts.append(s3d.at(s3d.material(s3d.box("console_body", 640, 280, 356), *STEEL), z=24))
    # 10 recessed dark charging pockets on top face (z=380..400)
    for i in range(10):
        px = -270 + i * 60
        parts.append(s3d.at(s3d.material(s3d.box(f"pocket_{i}", 44, 140, 20), *DARK), x=px, y=20, z=380))
        # Green status LED above each pocket
        parts.append(s3d.at(s3d.material(s3d.box(f"led_{i}", 16, 16, 10), *GREEN), x=px, y=-90, z=380))
    # Master power toggle on front face
    parts.append(s3d.at(s3d.material(s3d.box("master_power_toggle", 28, 16, 40), *RED), x=280, y=-140, z=200))
    asm = s3d.assembly("hazmat_dosimeter_charging_rack", *parts)
    z_min = s3d.bbox(asm, "-X-Y-Z").origin.z
    return s3d.at(asm, z=-z_min) if abs(z_min) > 0.01 else asm
