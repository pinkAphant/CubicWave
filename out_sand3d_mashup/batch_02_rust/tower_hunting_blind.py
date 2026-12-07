"""Compact timber hunting blind watchtower with enclosed half-walls 1840x1840x3500 mm."""
import sand3d as s3d

WOOD = ("pine", "#9E764A")
DECK = ("oak", "#865E38")
ROOF = ("bark", "#5E432B")


def build():
    parts = []
    for sx in (-800, 800):
        for sy in (-800, 800):
            parts.append(s3d.at(s3d.material(s3d.box(f"post_{sx}_{sy}", 130, 130, 3180), *WOOD), x=sx, y=sy, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("tie_f", 1600, 80, 90), *WOOD), y=-800, z=1320))
    parts.append(s3d.at(s3d.material(s3d.box("tie_b", 1600, 80, 90), *WOOD), y=800, z=1320))
    parts.append(s3d.at(s3d.material(s3d.box("tie_l", 80, 1600, 90), *WOOD), x=-800, z=1320))
    parts.append(s3d.at(s3d.material(s3d.box("tie_r", 80, 1600, 90), *WOOD), x=800, z=1320))
    parts.append(s3d.at(s3d.material(s3d.box("main_deck", 1840, 1840, 90), *DECK), z=2600))
    parts.append(s3d.at(s3d.material(s3d.box("parapet_f", 1720, 160, 960), *DECK), y=-820, z=2690))
    parts.append(s3d.at(s3d.material(s3d.box("parapet_b", 1720, 160, 960), *DECK), y=820, z=2690))
    parts.append(s3d.at(s3d.material(s3d.box("parapet_l", 160, 1520, 960), *DECK), x=-820, z=2690))
    parts.append(s3d.at(s3d.material(s3d.box("parapet_r", 160, 1520, 960), *DECK), x=820, z=2690))
    parts.append(s3d.at(s3d.material(s3d.box("lad_l", 50, 60, 2690), *WOOD), x=-240, y=-950, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("lad_r", 50, 60, 2690), *WOOD), x=240, y=-950, z=0))
    for rz in range(280, 2600, 340):
        parts.append(s3d.at(s3d.material(s3d.box(f"rung_{rz}", 480, 40, 36), *WOOD), y=-950, z=rz))
    parts.append(s3d.at(s3d.material(s3d.box("roof_slab", 2040, 2040, 90), *ROOF), z=3180))
    parts.append(s3d.at(s3d.material(s3d.wedge("roof_peak", 2020, 2020, 220), *ROOF), z=3270))
    return s3d.assembly("tower_hunting_blind", *parts)
