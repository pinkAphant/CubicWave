"""Elevated sniper nest watchtower ringed with burlap sandbag parapets 2200x2200x3900 mm."""
import sand3d as s3d

WOOD = ("walnut", "#6E4D34")
DECK = ("oak", "#8E643C")
BAG = ("fabric", "#A4926E")
IRON = ("steel", "#3B4046")


def build():
    parts = []
    for sx in (-980, 980):
        for sy in (-980, 980):
            parts.append(s3d.at(s3d.material(s3d.box(f"post_{sx}_{sy}", 130, 130, 3680), *WOOD), x=sx, y=sy, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("tie_f", 1960, 80, 90), *WOOD), y=-980, z=1320))
    parts.append(s3d.at(s3d.material(s3d.box("tie_b", 1960, 80, 90), *WOOD), y=980, z=1320))
    parts.append(s3d.at(s3d.material(s3d.box("tie_l", 80, 1960, 90), *WOOD), x=-980, z=1320))
    parts.append(s3d.at(s3d.material(s3d.box("tie_r", 80, 1960, 90), *WOOD), x=980, z=1320))
    parts.append(s3d.at(s3d.material(s3d.box("main_deck", 2200, 2200, 90), *DECK), z=2600))
    parts.append(s3d.at(s3d.material(s3d.box("parapet_f", 2080, 160, 960), *BAG), y=-1000, z=2690))
    parts.append(s3d.at(s3d.material(s3d.box("parapet_b", 2080, 160, 960), *BAG), y=1000, z=2690))
    parts.append(s3d.at(s3d.material(s3d.box("parapet_l", 160, 1880, 960), *BAG), x=-1000, z=2690))
    parts.append(s3d.at(s3d.material(s3d.box("parapet_r", 160, 1880, 960), *BAG), x=1000, z=2690))
    parts.append(s3d.at(s3d.material(s3d.box("lad_l", 50, 60, 2690), *WOOD), x=-240, y=-1130, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("lad_r", 50, 60, 2690), *WOOD), x=240, y=-1130, z=0))
    for rz in range(280, 2600, 340):
        parts.append(s3d.at(s3d.material(s3d.box(f"rung_{rz}", 480, 40, 36), *WOOD), y=-1130, z=rz))
    return s3d.assembly("tower_sandbag_sniper", *parts)
