"""Rust C12 ivory skin research table seated at z=0: aged ivory and walnut blueprint table with magnifying arm, drafting lamp, and tray."""
import sand3d as s3d

IVORY = ("painted_metal", "#E8E0CF")
WALNUT = ("walnut", "#4E3222")
BRASS = ("brass", "#C99A3E")
LAMP_LIGHT = ("light", "#FFE29A")
PAPER = ("fabric", "#F4EEDD")


def build():
    parts = []
    for sx in (-1, 1):
        for sy in (-1, 1):
            parts.append(s3d.at(s3d.material(s3d.box(f"leg_{sx}_{sy}", 60, 60, 820), *WALNUT), x=sx * 350, y=sy * 680, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("lower_shelf", 720, 1320, 30), *WALNUT), z=220))
    parts.append(s3d.at(s3d.material(s3d.box("tabletop", 800, 1500, 50), *IVORY), z=820))
    parts.append(s3d.at(s3d.material(s3d.box("blueprint_sheet", 620, 900, 10), *PAPER), x=-40, y=-120, z=870))
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("magnifier_arm", 24, 420), *BRASS), x=260, y=320, z=870))
        parts.append(s3d.at(s3d.material(s3d.torus("magnifier_ring", 180, 24), *BRASS), x=260, y=320, z=1270))
        parts.append(s3d.at(s3d.material(s3d.cylinder("lamp_stem", 24, 320), *BRASS), x=-300, y=520, z=870))
        parts.append(s3d.at(s3d.material(s3d.cone("lamp_shade", 200, 120, d2=60), *BRASS), x=-300, y=520, z=1190))
        parts.append(s3d.at(s3d.material(s3d.sphere("lamp_bulb", 60), *LAMP_LIGHT), x=-300, y=520, z=1180))
    parts.append(s3d.at(s3d.material(s3d.box("tray_floor", 220, 300, 20), *WALNUT), x=260, y=-480, z=870))
    parts.append(s3d.at(s3d.material(s3d.box("tray_wall_l", 20, 300, 60), *WALNUT), x=160, y=-480, z=870))
    parts.append(s3d.at(s3d.material(s3d.box("tray_wall_r", 20, 300, 60), *WALNUT), x=360, y=-480, z=870))
    parts.append(s3d.at(s3d.material(s3d.box("tray_wall_b", 220, 20, 60), *WALNUT), x=260, y=-340, z=870))
    return s3d.assembly("c12_ivory_research_table", *parts)
