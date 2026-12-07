"""Searchlight sentry watchtower with roof-mounted glowing floodlight 2200x2200x4500 mm."""
import sand3d as s3d

FRAME = ("steel", "#3C4248")
DECK = ("painted_metal", "#505A62")
ROOF = ("steel", "#363B40")
LAMP = ("light", "#FFF0B0")


def build():
    parts = []
    for sx in (-980, 980):
        for sy in (-980, 980):
            parts.append(s3d.at(s3d.material(s3d.box(f"post_{sx}_{sy}", 130, 130, 4180), *FRAME), x=sx, y=sy, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("tie_f", 1960, 80, 90), *FRAME), y=-980, z=1320))
    parts.append(s3d.at(s3d.material(s3d.box("tie_b", 1960, 80, 90), *FRAME), y=980, z=1320))
    parts.append(s3d.at(s3d.material(s3d.box("tie_l", 80, 1960, 90), *FRAME), x=-980, z=1320))
    parts.append(s3d.at(s3d.material(s3d.box("tie_r", 80, 1960, 90), *FRAME), x=980, z=1320))
    parts.append(s3d.at(s3d.material(s3d.box("main_deck", 2200, 2200, 90), *DECK), z=2600))
    parts.append(s3d.at(s3d.material(s3d.box("parapet_f", 2080, 160, 960), *DECK), y=-1000, z=2690))
    parts.append(s3d.at(s3d.material(s3d.box("parapet_b", 2080, 160, 960), *DECK), y=1000, z=2690))
    parts.append(s3d.at(s3d.material(s3d.box("parapet_l", 160, 1880, 960), *DECK), x=-1000, z=2690))
    parts.append(s3d.at(s3d.material(s3d.box("parapet_r", 160, 1880, 960), *DECK), x=1000, z=2690))
    parts.append(s3d.at(s3d.material(s3d.box("lad_l", 50, 60, 2690), *FRAME), x=-240, y=-1130, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("lad_r", 50, 60, 2690), *FRAME), x=240, y=-1130, z=0))
    for rz in range(280, 2600, 340):
        parts.append(s3d.at(s3d.material(s3d.box(f"rung_{rz}", 480, 40, 36), *FRAME), y=-1130, z=rz))
    parts.append(s3d.at(s3d.material(s3d.box("roof_slab", 2400, 2400, 90), *ROOF), z=4180))
    parts.append(s3d.at(s3d.material(s3d.wedge("roof_peak", 2380, 2380, 220), *ROOF), z=4270))
    parts.append(s3d.at(s3d.material(s3d.box("light_post", 70, 70, 260), *FRAME), y=-940, z=4300))
    parts.append(s3d.at(s3d.material(s3d.box("searchlight", 280, 220, 220), *LAMP), y=-1020, z=4520))
    return s3d.assembly("tower_spotlight_turret", *parts)
