"""Rust C12 copper skin research table seated at z=0: oxidized copper and hammered bronze blueprint table with magnifying arm, drafting lamp, and tray."""
import sand3d as s3d

COPPER = ("copper", "#B87333")
OXIDE = ("painted_metal", "#3A8E7E")
BRASS = ("brass", "#D8A84E")
PAPER = ("fabric", "#E8E0CC")
STEEL = ("steel", "#33383D")


def build():
    parts = []
    for sx in (-1, 1):
        for sy in (-1, 1):
            parts.append(s3d.at(s3d.material(s3d.box(f"leg_{sx}_{sy}", 50, 50, 820), *STEEL), x=sx * 700, y=sy * 320, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("lower_shelf", 1400, 640, 30), *OXIDE), z=220))
    parts.append(s3d.at(s3d.material(s3d.box("tabletop", 1500, 700, 50), *COPPER), z=820))
    parts.append(s3d.at(s3d.material(s3d.box("blueprint_sheet", 600, 420, 10), *PAPER), x=-200, z=870))
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("lamp_base", 120, 20), *BRASS), x=560, y=180, z=870))
        parts.append(s3d.at(s3d.material(s3d.cylinder("lamp_stem", 24, 380), *BRASS), x=560, y=180, z=890))
        parts.append(s3d.at(s3d.material(s3d.cone("lamp_shade", 180, 120, d2=60), *OXIDE), x=560, y=180, z=1270))
        parts.append(s3d.at(s3d.material(s3d.cylinder("mag_base", 100, 20), *BRASS), x=200, y=200, z=870))
        parts.append(s3d.at(s3d.material(s3d.cylinder("mag_arm", 20, 300), *BRASS), x=200, y=200, z=890))
        parts.append(s3d.at(s3d.material(s3d.torus("mag_ring", 140, 20), *BRASS), x=200, y=200, z=1190))
    parts.append(s3d.at(s3d.material(s3d.box("parts_tray", 260, 200, 60), *OXIDE), x=520, y=-180, z=870))
    return s3d.assembly("c12_copper_research_table", *parts)
