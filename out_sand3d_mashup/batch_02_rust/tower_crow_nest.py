"""Single-mast crow-nest lookout tower with braced steel support collar 1800x1800x3900 mm."""
import sand3d as s3d

FRAME = ("steel", "#444A50")
DECK = ("oak", "#946A42")
IRON = ("brushed_steel", "#707880")
LAMP = ("light", "#FFF0B0")


def build():
    parts = []
    for sx in (-780, 780):
        for sy in (-780, 780):
            parts.append(s3d.at(s3d.material(s3d.box(f"post_{sx}_{sy}", 130, 130, 3680), *FRAME), x=sx, y=sy, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("tie_f", 1560, 80, 90), *FRAME), y=-780, z=1320))
    parts.append(s3d.at(s3d.material(s3d.box("tie_b", 1560, 80, 90), *FRAME), y=780, z=1320))
    parts.append(s3d.at(s3d.material(s3d.box("tie_l", 80, 1560, 90), *FRAME), x=-780, z=1320))
    parts.append(s3d.at(s3d.material(s3d.box("tie_r", 80, 1560, 90), *FRAME), x=780, z=1320))
    parts.append(s3d.at(s3d.material(s3d.box("main_deck", 1800, 1800, 90), *DECK), z=2600))
    parts.append(s3d.at(s3d.material(s3d.box("parapet_f", 1680, 160, 960), *DECK), y=-800, z=2690))
    parts.append(s3d.at(s3d.material(s3d.box("parapet_b", 1680, 160, 960), *DECK), y=800, z=2690))
    parts.append(s3d.at(s3d.material(s3d.box("parapet_l", 160, 1480, 960), *DECK), x=-800, z=2690))
    parts.append(s3d.at(s3d.material(s3d.box("parapet_r", 160, 1480, 960), *DECK), x=800, z=2690))
    parts.append(s3d.at(s3d.material(s3d.box("lad_l", 50, 60, 2690), *FRAME), x=-240, y=-930, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("lad_r", 50, 60, 2690), *FRAME), x=240, y=-930, z=0))
    for rz in range(280, 2600, 340):
        parts.append(s3d.at(s3d.material(s3d.box(f"rung_{rz}", 480, 40, 36), *FRAME), y=-930, z=rz))
    parts.append(s3d.at(s3d.material(s3d.box("light_post", 70, 70, 260), *FRAME), y=-740, z=3650))
    parts.append(s3d.at(s3d.material(s3d.box("searchlight", 280, 220, 220), *LAMP), y=-820, z=3870))
    return s3d.assembly("tower_crow_nest", *parts)
