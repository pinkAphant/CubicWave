"""Abandoned rusted refrigerator lying flat on its back with door propped slightly ajar (740x1540x740 mm)."""
import sand3d as s3d

ENAMEL = ("painted_metal", "#B6A68E")
RUST = ("steel", "#6D3E24")
CHROME = ("chrome", "#BFC6CC")


def build():
    parts = []
    parts.append(s3d.material(s3d.box("fallen_body", 740, 1540, 620), *ENAMEL))
    # Door lying on top, propped slightly open at angle
    parts.append(s3d.at(s3d.chamfer(s3d.material(s3d.box("ajar_door", 720, 1460, 72), *ENAMEL), 16), x=-20, z=635, ry=10))
    parts.append(s3d.at(s3d.material(s3d.box("handle", 34, 210, 46), *CHROME), x=-290, y=-220, z=705))
    parts.append(s3d.at(s3d.material(s3d.box("rust_streak", 280, 640, 14), *RUST), x=160, y=180, z=620))
    asm = s3d.assembly("rusted_fridge_fallen_back", *parts)
    z_min = s3d.bbox(asm, "-X-Y-Z").origin.z
    return s3d.at(asm, z=-z_min) if abs(z_min) > 0.01 else asm
