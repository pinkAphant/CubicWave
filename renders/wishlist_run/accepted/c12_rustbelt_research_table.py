"""Flaking oxide and galvanized steel blueprint research table."""
import sand3d as s3d

OXIDE = ("painted_metal", "#8B3A2B")
STEEL = ("brushed_steel", "#9AA2A8")
PAPER = ("fabric", "#E8E2D0")
LAMP = ("light", "#FFE299")


def build():
    parts = []
    for x in (-350, 350):
        for y in (-650, 650):
            parts.append(s3d.at(s3d.material(s3d.box(f"table_leg_{x}_{y}", 50, 50, 740), *STEEL), x=x, y=y, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("table_top", 800, 1500, 50), *OXIDE), z=740))
    parts.append(s3d.at(s3d.material(s3d.box("blueprint_sheet", 600, 800, 10), *PAPER), x=-40, y=-100, z=790))
    parts.append(s3d.at(s3d.material(s3d.box("tray", 220, 300, 40), *STEEL), x=250, y=450, z=790))
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("lamp_stem", 24, 300), *STEEL), x=280, y=-500, z=790))
        parts.append(s3d.at(s3d.material(s3d.cylinder("lamp_shade", 180, 80), *LAMP), x=220, y=-500, z=1090))
        parts.append(s3d.at(s3d.material(s3d.torus("magnifier_ring", 160, 20), *STEEL), x=-220, y=350, z=800))
    return s3d.assembly("c12_rustbelt_research_table", *parts)
