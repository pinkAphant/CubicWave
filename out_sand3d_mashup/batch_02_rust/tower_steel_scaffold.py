"""Modular tubular steel construction scaffold tower with plank walkway 2200x1500x3600 mm."""
import sand3d as s3d

FRAME = ("painted_metal", "#4E6878")
DECK = ("pine", "#B08A5A")
IRON = ("steel", "#3C4147")


def build():
    parts = []
    for sx in (-980, 980):
        for sy in (-630, 630):
            parts.append(s3d.at(s3d.material(s3d.box(f"post_{sx}_{sy}", 130, 130, 3680), *FRAME), x=sx, y=sy, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("tie_f", 1960, 80, 90), *FRAME), y=-630, z=1320))
    parts.append(s3d.at(s3d.material(s3d.box("tie_b", 1960, 80, 90), *FRAME), y=630, z=1320))
    parts.append(s3d.at(s3d.material(s3d.box("tie_l", 80, 1260, 90), *FRAME), x=-980, z=1320))
    parts.append(s3d.at(s3d.material(s3d.box("tie_r", 80, 1260, 90), *FRAME), x=980, z=1320))
    parts.append(s3d.at(s3d.material(s3d.box("main_deck", 2200, 1500, 90), *DECK), z=2600))
    parts.append(s3d.at(s3d.material(s3d.box("parapet_f", 2080, 160, 960), *DECK), y=-650, z=2690))
    parts.append(s3d.at(s3d.material(s3d.box("parapet_b", 2080, 160, 960), *DECK), y=650, z=2690))
    parts.append(s3d.at(s3d.material(s3d.box("parapet_l", 160, 1180, 960), *DECK), x=-1000, z=2690))
    parts.append(s3d.at(s3d.material(s3d.box("parapet_r", 160, 1180, 960), *DECK), x=1000, z=2690))
    parts.append(s3d.at(s3d.material(s3d.box("lad_l", 50, 60, 2690), *FRAME), x=-240, y=-780, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("lad_r", 50, 60, 2690), *FRAME), x=240, y=-780, z=0))
    for rz in range(280, 2600, 340):
        parts.append(s3d.at(s3d.material(s3d.box(f"rung_{rz}", 480, 40, 36), *FRAME), y=-780, z=rz))
    return s3d.assembly("tower_steel_scaffold", *parts)
