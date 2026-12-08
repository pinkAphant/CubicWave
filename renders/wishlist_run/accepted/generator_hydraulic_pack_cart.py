"""Wheeled hydraulic power-pack cart with 80L reservoir, motor, cooler, and manifold."""
import sand3d as s3d

STEEL = ("steel", "#45494E")
BLUE = ("painted_metal", "#2E5A88")
ALU = ("aluminium", "#A2A8AE")
BLACK = ("rubber", "#1E2024")


def build():
    parts = []
    with s3d.facets(10):
        for sx in (-280, 280):
            for sy in (-410, 410):
                parts.append(s3d.at(s3d.material(s3d.cylinder(f"wheel_{sx}_{sy}", 140, 60), *BLACK), x=sx, y=sy, z=70, ry=90))
    parts.append(s3d.at(s3d.material(s3d.box("chassis", 720, 980, 40), *STEEL), z=120))
    with s3d.facets(14):
        parts.append(s3d.at(s3d.material(s3d.cylinder("oil_reservoir", 420, 560), *BLUE), x=-80, y=80, z=160))
        parts.append(s3d.at(s3d.material(s3d.cylinder("motor_canopy", 260, 220), *BLUE), x=-80, y=80, z=720))
        parts.append(s3d.at(s3d.material(s3d.cylinder("manifold_body", 120, 240), *ALU), x=220, y=-260, z=320, ry=90))
    parts.append(s3d.at(s3d.material(s3d.box("cooler_core", 140, 320, 420), *ALU), x=240, y=120, z=160))
    for i in range(5):
        parts.append(s3d.at(s3d.material(s3d.box(f"cooler_fin_{i}", 160, 20, 400), *ALU), x=240, y=-20 + i * 70, z=170))
    return s3d.assembly("generator_hydraulic_pack_cart", *parts)
