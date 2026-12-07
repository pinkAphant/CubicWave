"""Wide compound perimeter sentry scaffold with double sandbag parapet 2600x1900x4100 mm."""
import sand3d as s3d

WOOD = ("oak", "#8C643C")
DECK = ("pine", "#A67E50")
BAG = ("fabric", "#9C8A66")
ROOF = ("painted_metal", "#5A666E")


def build():
    parts = []
    for sx in (-1180, 1180):
        for sy in (-830, 830):
            parts.append(s3d.at(s3d.material(s3d.box(f"post_{sx}_{sy}", 130, 130, 3780), *WOOD), x=sx, y=sy, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("tie_f", 2360, 80, 90), *WOOD), y=-830, z=1320))
    parts.append(s3d.at(s3d.material(s3d.box("tie_b", 2360, 80, 90), *WOOD), y=830, z=1320))
    parts.append(s3d.at(s3d.material(s3d.box("tie_l", 80, 1660, 90), *WOOD), x=-1180, z=1320))
    parts.append(s3d.at(s3d.material(s3d.box("tie_r", 80, 1660, 90), *WOOD), x=1180, z=1320))
    parts.append(s3d.at(s3d.material(s3d.box("mid_deck", 2440, 1740, 80), *DECK), z=1380))
    parts.append(s3d.at(s3d.material(s3d.box("main_deck", 2600, 1900, 90), *DECK), z=2600))
    parts.append(s3d.at(s3d.material(s3d.box("parapet_f", 2480, 160, 960), *BAG), y=-850, z=2690))
    parts.append(s3d.at(s3d.material(s3d.box("parapet_b", 2480, 160, 960), *BAG), y=850, z=2690))
    parts.append(s3d.at(s3d.material(s3d.box("parapet_l", 160, 1580, 960), *BAG), x=-1200, z=2690))
    parts.append(s3d.at(s3d.material(s3d.box("parapet_r", 160, 1580, 960), *BAG), x=1200, z=2690))
    parts.append(s3d.at(s3d.material(s3d.box("lad_l", 50, 60, 2690), *WOOD), x=-240, y=-980, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("lad_r", 50, 60, 2690), *WOOD), x=240, y=-980, z=0))
    for rz in range(280, 2600, 340):
        parts.append(s3d.at(s3d.material(s3d.box(f"rung_{rz}", 480, 40, 36), *WOOD), y=-980, z=rz))
    parts.append(s3d.at(s3d.material(s3d.box("roof_slab", 2800, 2100, 90), *ROOF), z=3780))
    parts.append(s3d.at(s3d.material(s3d.wedge("roof_peak", 2780, 2080, 220), *ROOF), z=3870))
    return s3d.assembly("tower_compound_gate", *parts)
