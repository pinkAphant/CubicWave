"""Classic tubular chrome sedan roof basket with 4 rain-gutter clamp feet (1240x1020x195 mm)."""
import sand3d as s3d

CHROME = ("chrome", "#CFD6DC")
RUBBER = ("rubber", "#222426")


def build():
    parts = []
    # 4 gutter clamp feet
    for sx in (-560, 560):
        for sy in (-380, 380):
            parts.append(s3d.at(s3d.material(s3d.box(f"foot_pad_{sx}_{sy}", 34, 48, 16), *RUBBER), x=sx, y=sy, z=0))
            parts.append(s3d.at(s3d.material(s3d.box(f"foot_leg_{sx}_{sy}", 22, 26, 95), *CHROME), x=sx, y=sy, z=16))
    # Lower & upper perimeter rails
    for rz in (100, 178):
        parts.append(s3d.at(s3d.material(s3d.box(f"rail_f_{rz}", 1140, 18, 18), *CHROME), y=-490, z=rz))
        parts.append(s3d.at(s3d.material(s3d.box(f"rail_b_{rz}", 1140, 18, 18), *CHROME), y=490, z=rz))
        parts.append(s3d.at(s3d.material(s3d.box(f"rail_l_{rz}", 18, 1000, 18), *CHROME), x=-560, z=rz))
        parts.append(s3d.at(s3d.material(s3d.box(f"rail_r_{rz}", 18, 1000, 18), *CHROME), x=560, z=rz))
    # Corner uprights + 5 floor crossbars
    for sx in (-560, 560):
        for sy in (-490, 490):
            parts.append(s3d.at(s3d.material(s3d.box(f"post_{sx}_{sy}", 18, 18, 86), *CHROME), x=sx, y=sy, z=104))
    for cy in (-360, -180, 0, 180, 360):
        parts.append(s3d.at(s3d.material(s3d.box(f"cross_{cy}", 1120, 20, 14), *CHROME), y=cy, z=100))
    asm = s3d.assembly("roof_rack_chrome_sedan_basket", *parts)
    z_min = s3d.bbox(asm, "-X-Y-Z").origin.z
    return s3d.at(asm, z=-z_min) if abs(z_min) > 0.01 else asm
