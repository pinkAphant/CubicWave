"""Two-tier compound defense watchtower with mid-level firing deck 2300x2300x4600 mm."""
import sand3d as s3d

FRAME = ("steel", "#40464C")
DECK = ("painted_metal", "#5C686E")
ROOF = ("painted_metal", "#4C5852")


def build():
    parts = []
    for sx in (-1030, 1030):
        for sy in (-1030, 1030):
            parts.append(s3d.at(s3d.material(s3d.box(f"post_{sx}_{sy}", 130, 130, 4280), *FRAME), x=sx, y=sy, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("tie_f", 2060, 80, 90), *FRAME), y=-1030, z=1320))
    parts.append(s3d.at(s3d.material(s3d.box("tie_b", 2060, 80, 90), *FRAME), y=1030, z=1320))
    parts.append(s3d.at(s3d.material(s3d.box("tie_l", 80, 2060, 90), *FRAME), x=-1030, z=1320))
    parts.append(s3d.at(s3d.material(s3d.box("tie_r", 80, 2060, 90), *FRAME), x=1030, z=1320))
    parts.append(s3d.at(s3d.material(s3d.box("mid_deck", 2140, 2140, 80), *DECK), z=1380))
    parts.append(s3d.at(s3d.material(s3d.box("main_deck", 2300, 2300, 90), *DECK), z=2600))
    parts.append(s3d.at(s3d.material(s3d.box("parapet_f", 2180, 160, 960), *DECK), y=-1050, z=2690))
    parts.append(s3d.at(s3d.material(s3d.box("parapet_b", 2180, 160, 960), *DECK), y=1050, z=2690))
    parts.append(s3d.at(s3d.material(s3d.box("parapet_l", 160, 1980, 960), *DECK), x=-1050, z=2690))
    parts.append(s3d.at(s3d.material(s3d.box("parapet_r", 160, 1980, 960), *DECK), x=1050, z=2690))
    parts.append(s3d.at(s3d.material(s3d.box("lad_l", 50, 60, 2690), *FRAME), x=-240, y=-1180, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("lad_r", 50, 60, 2690), *FRAME), x=240, y=-1180, z=0))
    for rz in range(280, 2600, 340):
        parts.append(s3d.at(s3d.material(s3d.box(f"rung_{rz}", 480, 40, 36), *FRAME), y=-1180, z=rz))
    parts.append(s3d.at(s3d.material(s3d.box("roof_slab", 2500, 2500, 90), *ROOF), z=4280))
    parts.append(s3d.at(s3d.material(s3d.wedge("roof_peak", 2480, 2480, 220), *ROOF), z=4370))
    return s3d.assembly("tower_double_bunker", *parts)
