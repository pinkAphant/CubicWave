"""C12 electric violet and chrome blueprint research table."""
import sand3d as s3d

VIOLET = ("painted_metal", "#7B2CBF")
CHROME = ("chrome", "#CFD4DA")
DARK = ("painted_metal", "#23262C")
PAPER = ("plastic", "#E8E4D8")
LIGHT = ("light", "#FFE45E")


def build():
    parts = []
    for x in (-340, 340):
        for y in (-640, 640):
            parts.append(s3d.at(s3d.material(s3d.box(f"table_leg_{x}_{y}", 60, 60, 720), *DARK), x=x, y=y, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("table_apron", 760, 1460, 120), *VIOLET), z=620))
    parts.append(s3d.at(s3d.material(s3d.box("table_top", 800, 1500, 60), *CHROME), z=740))
    parts.append(s3d.at(s3d.material(s3d.box("blueprint_sheet", 520, 700, 10), *PAPER), x=-40, y=-100, z=800))
    parts.append(s3d.at(s3d.material(s3d.box("drafting_lamp_arm", 30, 30, 320), *CHROME), x=280, y=420, z=800))
    parts.append(s3d.at(s3d.material(s3d.box("drafting_lamp_head", 180, 100, 60), *LIGHT), x=200, y=420, z=1080))
    parts.append(s3d.at(s3d.material(s3d.box("magnifier_arm", 30, 30, 300), *CHROME), x=-280, y=250, z=800))
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.torus("magnifier_ring", 180, 24), *VIOLET), x=-220, y=250, z=1040))
    parts.append(s3d.at(s3d.material(s3d.box("parts_tray", 220, 300, 50), *VIOLET), x=250, y=-450, z=800))
    return s3d.assembly("c12_cyber_research_table", *parts)
