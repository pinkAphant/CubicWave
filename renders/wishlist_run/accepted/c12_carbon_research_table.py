"""Woven carbon and anodized red blueprint research table."""
import sand3d as s3d

CARBON = ("painted_metal", "#1E2024")
RED = ("painted_metal", "#D92B2B")
STEEL = ("brushed_steel", "#AEB5BC")
PAPER = ("plastic", "#E8E4D8")
GLASS = ("glass", "#D8EEF2")
LENS = ("glass", "#B8E4EC")
LIGHT = ("light", "#FFE299")


def build():
    parts = []
    for x in (-680, 680):
        for y in (-340, 340):
            parts.append(s3d.at(s3d.material(s3d.box(f"table_leg_{x}_{y}", 60, 60, 820), *STEEL), x=x, y=y, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("carbon_tabletop", 1500, 800, 60), *CARBON), z=820))
    parts.append(s3d.at(s3d.material(s3d.box("red_edge_trim", 1500, 24, 24), *RED), y=-400, z=850))
    parts.append(s3d.at(s3d.material(s3d.box("blueprint_sheet", 620, 440, 10), *PAPER), x=-180, z=880))
    parts.append(s3d.at(s3d.material(s3d.box("drafting_lamp_base", 120, 120, 24), *RED), x=520, y=220, z=880))
    parts.append(s3d.at(s3d.material(s3d.box("drafting_lamp_arm", 24, 24, 300), *STEEL), x=520, y=220, z=904))
    parts.append(s3d.at(s3d.material(s3d.box("drafting_lamp_shade", 180, 100, 50), *RED), x=430, y=120, z=1180))
    parts.append(s3d.at(s3d.material(s3d.box("drafting_lamp_glow", 140, 70, 12), *LIGHT), x=430, y=120, z=1174))
    parts.append(s3d.at(s3d.material(s3d.box("magnifier_arm", 24, 24, 360), *RED), x=-520, y=180, z=880))
    parts.append(s3d.at(s3d.material(s3d.box("magnifier_lens", 180, 180, 20), *LENS), x=-420, y=80, z=1220))
    parts.append(s3d.at(s3d.material(s3d.box("parts_tray", 260, 180, 50), *RED), x=480, y=-220, z=880))
    return s3d.assembly("c12_carbon_research_table", *parts)
