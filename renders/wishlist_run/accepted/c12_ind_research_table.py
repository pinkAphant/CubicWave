"""Rust C12 industrial skin research table seated at z=0: safety orange and dark slate blueprint table with magnifying arm, drafting lamp, and tray."""
import sand3d as s3d

ORANGE = ("painted_metal", "#F06418")
SLATE = ("painted_metal", "#2F353B")
STEEL = ("brushed_steel", "#A7B0B8")
PAPER = ("plastic", "#E8E2D0")
GLASS = ("glass", "#D8EEF2")
LIGHT = ("light", "#FFE296")


def build():
    parts = []
    for sx in (-1, 1):
        for sy in (-1, 1):
            parts.append(s3d.at(s3d.material(s3d.box(f"leg_{sx}_{sy}", 50, 50, 820), *SLATE), x=sx * 700, y=sy * 350, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("lower_shelf", 1400, 700, 30), *SLATE), z=220))
    parts.append(s3d.at(s3d.material(s3d.box("desk_top", 1500, 800, 50), *ORANGE), z=820))
    parts.append(s3d.at(s3d.material(s3d.box("blueprint_sheet", 600, 420, 10), *PAPER), x=-150, z=870))
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("magnifier_arm", 24, 320), *STEEL), x=350, y=150, z=870))
        parts.append(s3d.at(s3d.material(s3d.torus("magnifier_ring", 180, 24), *STEEL), x=350, y=150, z=1160))
        parts.append(s3d.at(s3d.material(s3d.cylinder("lamp_post", 24, 360), *STEEL), x=-600, y=250, z=870))
        parts.append(s3d.at(s3d.material(s3d.cone("lamp_shade", 180, 120, d2=60), *ORANGE), x=-600, y=250, z=1230))
        parts.append(s3d.at(s3d.material(s3d.cylinder("lamp_bulb", 60, 20), *LIGHT), x=-600, y=250, z=1220))
    parts.append(s3d.at(s3d.material(s3d.box("parts_tray", 260, 200, 60), *SLATE), x=550, y=-200, z=870))
    return s3d.assembly("c12_ind_research_table", *parts)
