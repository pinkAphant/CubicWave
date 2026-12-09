"""Desert-tan and olive blueprint research table with magnifier and drafting lamp."""
import sand3d as s3d

TAN = ("painted_metal", "#C8B08A")
OLIVE = ("painted_metal", "#555D42")
STEEL = ("steel", "#343A40")
PAPER = ("plastic", "#E8E0C8")
LAMP = ("light", "#FFE299")

WIDTH = 800
DEPTH = 1000
HEIGHT = 1500


def build():
    parts = []
    with s3d.facets(8):
        for sx in (-320, 320):
            for sy in (-420, 420):
                parts.append(s3d.at(s3d.material(s3d.box(f"table_leg_{sx}_{sy}", 60, 60, 720), *STEEL), x=sx, y=sy, z=0))
        parts.append(s3d.at(s3d.material(s3d.box("table_top", WIDTH, DEPTH, 60), *TAN), z=720))
        parts.append(s3d.at(s3d.material(s3d.box("blueprint_sheet", 520, 620, 12), *PAPER), x=-40, y=-40, z=780))
        parts.append(s3d.at(s3d.material(s3d.box("parts_tray", 220, 300, 50), *OLIVE), x=250, y=220, z=780))
        parts.append(s3d.at(s3d.material(s3d.cylinder("magnifier_stand", 30, 420), *STEEL), x=-260, y=220, z=780))
        parts.append(s3d.at(s3d.material(s3d.cylinder("magnifier_arm", 24, 300), *STEEL), x=-260, y=220, z=1180, ry=65))
        parts.append(s3d.at(s3d.material(s3d.torus("magnifier_ring", 150, 24), *OLIVE), x=-20, y=20, z=1120))
        parts.append(s3d.at(s3d.material(s3d.cylinder("drafting_lamp_post", 24, 620), *STEEL), x=280, y=320, z=780))
        parts.append(s3d.at(s3d.material(s3d.cylinder("drafting_lamp_arm", 20, 260), *STEEL), x=280, y=320, z=1380, ry=-65))
        parts.append(s3d.at(s3d.material(s3d.cone("drafting_lamp_shade", 180, 120, d2=60), *OLIVE), x=120, y=120, z=1320))
        parts.append(s3d.at(s3d.material(s3d.cylinder("drafting_lamp_bulb", 70, 20), *LAMP), x=120, y=120, z=1320))
    return s3d.assembly("c12_sandstorm_research_table", *parts)
