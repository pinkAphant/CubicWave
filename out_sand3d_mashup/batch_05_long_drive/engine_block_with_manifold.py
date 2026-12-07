"""Complete inline-4 engine block with stamped red valve cover and rusted 4-runner exhaust header (560x410x490 mm)."""
import sand3d as s3d

BLOCK = ("steel", "#4A4D52")
VALVE_RED = ("painted_metal", "#9C2C24")
HEADER_RUST = ("steel", "#7D4628")
ALU = ("aluminium", "#A8AEB4")


def build():
    parts = []
    parts.append(s3d.material(s3d.box("oil_pan", 480, 220, 105), *BLOCK))
    parts.append(s3d.at(s3d.material(s3d.box("block_mid", 495, 235, 195), *BLOCK), z=105))
    parts.append(s3d.at(s3d.material(s3d.box("cyl_head", 490, 225, 105), *ALU), z=300))
    parts.append(s3d.at(s3d.chamfer(s3d.material(s3d.box("valve_cover", 460, 175, 82), *VALVE_RED), 14), z=405))
    with s3d.facets(12):
        parts.append(s3d.at(s3d.material(s3d.cylinder("oil_cap", 54, 24), *BLOCK), x=-155, z=484))
        # 4-runner rusted exhaust header on side
        for i in range(4):
            rx = -150 + i * 100
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"runner_{i}", 42, 115), *HEADER_RUST), x=rx, y=-115, z=345, rx=90))
        parts.append(s3d.at(s3d.material(s3d.cylinder("collector", 58, 380), *HEADER_RUST), x=-185, y=-210, z=310, ry=90))
    asm = s3d.assembly("engine_block_with_manifold", *parts)
    z_min = s3d.bbox(asm, "-X-Y-Z").origin.z
    return s3d.at(asm, z=-z_min) if abs(z_min) > 0.01 else asm
