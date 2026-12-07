"""Narrow corrugated steel desert checkpoint guard booth with 3-sided window counter (1450x1450x2480 mm)."""
import sand3d as s3d

OLIVE = ("painted_metal", "#546046")
RUST = ("steel", "#6D4128")
PINE = ("pine", "#8C6D4A")


def build():
    parts = []
    parts.append(s3d.material(s3d.box("base", 1320, 1320, 80), *PINE))
    # Lower armored corrugated skirt
    parts.append(s3d.at(s3d.material(s3d.box("skirt_f", 1300, 36, 1020), *OLIVE), y=-640, z=80))
    parts.append(s3d.at(s3d.material(s3d.box("skirt_l", 36, 1300, 1020), *OLIVE), x=-640, z=80))
    parts.append(s3d.at(s3d.material(s3d.box("skirt_r", 36, 1300, 1020), *OLIVE), x=640, z=80))
    parts.append(s3d.at(s3d.material(s3d.box("wall_b", 1300, 36, 2140), *OLIVE), y=640, z=80))
    # 4 corner posts supporting roof above open viewing band
    for sx in (-630, 630):
        for sy in (-630, 630):
            parts.append(s3d.at(s3d.material(s3d.box(f"post_{sx}_{sy}", 75, 75, 2180), *RUST), x=sx, y=sy, z=80))
    # Exterior inspection counter shelf
    parts.append(s3d.at(s3d.material(s3d.box("counter", 1360, 260, 40), *PINE), y=-740, z=1070))
    # Overhanging sloped tin roof
    parts.append(s3d.at(s3d.material(s3d.box("roof", 1620, 1620, 34), *RUST), z=2320, rx=-7))
    asm = s3d.assembly("corrugated_shack_guard_booth", *parts)
    z_min = s3d.bbox(asm, "-X-Y-Z").origin.z
    return s3d.at(asm, z=-z_min) if abs(z_min) > 0.01 else asm
