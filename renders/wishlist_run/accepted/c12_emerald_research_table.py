"""Deep emerald and brass blueprint research table with magnifying arm."""
import sand3d as s3d

EMERALD = ("painted_metal", "#146B3A")
BRASS = ("brass", "#D4A843")
STEEL = ("steel", "#343A40")
PAPER = ("fabric", "#E8E2CC")
LAMP = ("light", "#FFE28A")

W, D, H = 800, 1000, 1500


def build():
    parts = []
    for sx in (-340, 340):
        for sy in (-440, 440):
            parts.append(s3d.at(s3d.material(s3d.box(f"leg_{sx}_{sy}", 60, 60, 820), *STEEL), x=sx, y=sy, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("lower_shelf", 720, 880, 40), *EMERALD), z=240))
    parts.append(s3d.at(s3d.material(s3d.box("desk_top", W, D, 60), *EMERALD), z=820))
    parts.append(s3d.at(s3d.material(s3d.box("brass_edge", W, 24, 24), *BRASS), y=-488, z=856))
    parts.append(s3d.at(s3d.material(s3d.box("blueprint_sheet", 520, 620, 12), *PAPER), x=-40, y=-40, z=880))
    parts.append(s3d.at(s3d.material(s3d.box("tray", 220, 300, 60), *BRASS), x=260, y=220, z=880))
    parts.append(s3d.at(s3d.material(s3d.box("lamp_post", 30, 30, 420), *BRASS), x=-300, y=320, z=880))
    parts.append(s3d.at(s3d.material(s3d.box("lamp_arm", 240, 30, 30), *BRASS), x=-190, y=320, z=1270))
    parts.append(s3d.at(s3d.material(s3d.box("lamp_head", 180, 120, 60), *LAMP), x=-80, y=320, z=1240))
    parts.append(s3d.at(s3d.material(s3d.box("mag_post", 24, 24, 340), *BRASS), x=220, y=-180, z=880))
    parts.append(s3d.at(s3d.material(s3d.box("mag_arm", 24, 220, 24), *BRASS), x=220, y=-280, z=1196))
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.torus("magnifier_ring", 140, 24), *BRASS), x=220, y=-360, z=1120))
    return s3d.assembly("c12_emerald_research_table", *parts)
