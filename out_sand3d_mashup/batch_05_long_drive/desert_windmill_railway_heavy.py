"""Heavy cyclone-braced railway water-stop windmill with oversized 16-blade rotor (2100x2150x4600 mm)."""
import sand3d as s3d

STEEL_DARK = ("steel", "#4C5054")
GALV = ("brushed_steel", "#9CA2A8")
RUST = ("steel", "#7A4528")


def build():
    parts = []
    for sx, ry in ((-560, 7), (560, -7)):
        for sy, rx in ((-560, -7), (560, 7)):
            parts.append(s3d.at(s3d.material(s3d.box(f"leg_{sx}_{sy}", 68, 68, 3750), *STEEL_DARK), x=sx, y=sy, z=0, rx=rx, ry=ry))
    for hz, span in ((900, 980), (1850, 780), (2800, 580)):
        parts.append(s3d.at(s3d.material(s3d.box(f"g_f_{hz}", span, 36, 36), *RUST), y=-span // 2, z=hz))
        parts.append(s3d.at(s3d.material(s3d.box(f"g_b_{hz}", span, 36, 36), *RUST), y=span // 2, z=hz))
        parts.append(s3d.at(s3d.material(s3d.box(f"g_l_{hz}", 36, span, 36), *RUST), x=-span // 2, z=hz))
        parts.append(s3d.at(s3d.material(s3d.box(f"g_r_{hz}", 36, span, 36), *RUST), x=span // 2, z=hz))
    parts.append(s3d.at(s3d.material(s3d.box("heavy_head", 240, 420, 260), *RUST), z=3700))
    with s3d.facets(16):
        parts.append(s3d.at(s3d.material(s3d.torus("rotor_rim", 1680, 34), *GALV), y=-290, z=3830, rx=90))
    for i in range(16):
        parts.append(s3d.at(s3d.material(s3d.box(f"blade_{i}", 115, 18, 720), *GALV), y=-295, z=3830, ry=i * 22.5))
    parts.append(s3d.at(s3d.material(s3d.box("tail_boom", 42, 1280, 42), *STEEL_DARK), y=780, z=3820))
    parts.append(s3d.at(s3d.material(s3d.box("tail_vane", 22, 740, 560), *RUST), y=1320, z=3560))
    asm = s3d.assembly("desert_windmill_railway_heavy", *parts)
    z_min = s3d.bbox(asm, "-X-Y-Z").origin.z
    return s3d.at(asm, z=-z_min) if abs(z_min) > 0.01 else asm
