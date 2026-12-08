"""Heavy-duty V12 diesel truck engine seated at z=0."""
import sand3d as s3d

GOLD = ("painted_metal", "#D89A24")
DARK = ("steel", "#2A2E34")
ALU = ("aluminium", "#B8C0C8")
RUST = ("painted_metal", "#7A3E26")


def build():
    parts = []
    # Massive lower block seated at z=0
    parts.append(s3d.at(s3d.material(s3d.box("block_lower", 420, 1280, 320), *DARK), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("block_upper", 460, 1280, 220), *GOLD), z=320))

    # Twin exhaust manifolds on outer sides
    for sx in (-1, 1):
        parts.append(s3d.at(s3d.material(s3d.box(f"exhaust_manifold_{sx}", 60, 1180, 120), *RUST), x=sx * 260, z=420))

    # Twelve individual cylinder heads (6 per bank)
    for sx in (-1, 1):
        for i in range(6):
            y = -520 + i * 208
            parts.append(s3d.at(s3d.material(s3d.box(f"cyl_head_{sx}_{i}", 180, 180, 140), *ALU), x=sx * 140, y=y, z=540))

    # Spin-on oil filters
    with s3d.facets(12):
        for i in range(4):
            y = -420 + i * 280
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"oil_filter_{i}", 90, 160), *DARK), x=280, y=y, z=200, ry=90))

    # Flywheel housing at rear (+Y)
    with s3d.facets(12):
        parts.append(s3d.at(s3d.material(s3d.cylinder("flywheel_housing", 560, 180), *GOLD), y=640, z=280, rx=90))

    asm = s3d.assembly("engine_diesel_v12_block", *parts)
    z_min = s3d.bbox(asm, "-X-Y-Z").origin.z
    return s3d.at(asm, z=-z_min) if abs(z_min) > 0.01 else asm
