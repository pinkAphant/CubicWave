"""Rust C12 copper skin research table seated at z=0: oxidized copper (#3a8e7e) and hammered bronze (#b87333) blueprint research table with magnifying arm, drafting lamp, and tray. Use `s3d.facets(8)` for curved solids and keep all parts grounded cleanly at z=0."""
import sand3d as s3d

COPPER = ("copper", "#3A8E7E")
BRONZE = ("copper", "#B87333")
STEEL = ("brushed_steel", "#AEB5BC")
PAPER = ("birch", "#E8E0CC")
DARK = ("painted_metal", "#24282C")
GLOW = ("light", "#FFD878")

WIDTH = 1500
DEPTH = 800
HEIGHT = 1000


def build():
    parts = []
    for x in (-670, 670):
        for y in (-320, 320):
            parts.append(s3d.at(s3d.material(s3d.box(f"table_leg_{x}_{y}", 70, 70, 780), *STEEL), x=x, y=y, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("lower_shelf", 1320, 620, 40), *BRONZE), z=220))
    parts.append(s3d.at(s3d.material(s3d.box("tabletop", WIDTH, DEPTH, 60), *COPPER), z=780))
    parts.append(s3d.at(s3d.material(s3d.box("copper_trim", WIDTH - 40, DEPTH - 40, 20), *BRONZE), z=840))
    parts.append(s3d.at(s3d.material(s3d.box("blueprint_sheet", 620, 420, 12), *PAPER), x=-180, y=-40, z=860))
    parts.append(s3d.at(s3d.material(s3d.box("tool_tray", 260, 360, 50), *DARK), x=520, y=40, z=860))
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("lamp_base", 140, 30), *BRONZE), x=-560, y=180, z=860))
        parts.append(s3d.at(s3d.material(s3d.cylinder("lamp_stem", 30, 300), *STEEL), x=-560, y=180, z=890))
        parts.append(s3d.at(s3d.material(s3d.cone("lamp_shade", 220, 120, d2=80), *BRONZE), x=-560, y=180, z=1160))
        parts.append(s3d.at(s3d.material(s3d.sphere("lamp_bulb", 70), *GLOW), x=-560, y=180, z=1130))
        parts.append(s3d.at(s3d.material(s3d.cylinder("mag_stand", 30, 220), *STEEL), x=220, y=180, z=860))
        parts.append(s3d.at(s3d.material(s3d.torus("mag_ring", 180, 24), *BRONZE), x=220, y=180, z=1080, rx=90))
    return s3d.assembly("c12_copper_research_table", *parts)
