"""Classic Rust wooden watchtower with four posts, ladder, and parapet deck 2100x2100x3800 mm."""
import sand3d as s3d

WOOD = ("oak", "#8E643C")
DECK = ("pine", "#A88052")
IRON = ("steel", "#3D4248")


def build():
    parts = []
    for sx in (-930, 930):
        for sy in (-930, 930):
            parts.append(s3d.at(s3d.material(s3d.box(f"post_{sx}_{sy}", 130, 130, 3680), *WOOD), x=sx, y=sy, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("tie_f", 1860, 80, 90), *WOOD), y=-930, z=1320))
    parts.append(s3d.at(s3d.material(s3d.box("tie_b", 1860, 80, 90), *WOOD), y=930, z=1320))
    parts.append(s3d.at(s3d.material(s3d.box("tie_l", 80, 1860, 90), *WOOD), x=-930, z=1320))
    parts.append(s3d.at(s3d.material(s3d.box("tie_r", 80, 1860, 90), *WOOD), x=930, z=1320))
    parts.append(s3d.at(s3d.material(s3d.box("main_deck", 2100, 2100, 90), *DECK), z=2600))
    parts.append(s3d.at(s3d.material(s3d.box("parapet_f", 1980, 160, 960), *DECK), y=-950, z=2690))
    parts.append(s3d.at(s3d.material(s3d.box("parapet_b", 1980, 160, 960), *DECK), y=950, z=2690))
    parts.append(s3d.at(s3d.material(s3d.box("parapet_l", 160, 1780, 960), *DECK), x=-950, z=2690))
    parts.append(s3d.at(s3d.material(s3d.box("parapet_r", 160, 1780, 960), *DECK), x=950, z=2690))
    parts.append(s3d.at(s3d.material(s3d.box("lad_l", 50, 60, 2690), *WOOD), x=-240, y=-1080, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("lad_r", 50, 60, 2690), *WOOD), x=240, y=-1080, z=0))
    for rz in range(280, 2600, 340):
        parts.append(s3d.at(s3d.material(s3d.box(f"rung_{rz}", 480, 40, 36), *WOOD), y=-1080, z=rz))
    return s3d.assembly("tower_timber_four_post", *parts)
